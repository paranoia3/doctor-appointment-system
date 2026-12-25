"""Experiment E2 (PoC): 100 simultaneous booking requests for one slot, 10 runs, real HTTP.

For each configuration the script starts gunicorn with the chosen protection levels, then in each run
creates one doctor with one free slot, releases 100 client threads at once and counts the results.
Usage:  python experiments/e2_concurrency.py [--runs 10] [--clients 100] [--only "constraint only"]
"""
import argparse, json, os, statistics, subprocess, sys, threading, time
from datetime import datetime, timezone

import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django  # noqa: E402

django.setup()
from booking import services  # noqa: E402
from booking.models import Appointment  # noqa: E402
from catalog.models import Doctor  # noqa: E402

PORT = 8765
BASE = f"http://127.0.0.1:{PORT}/api/v1"
CONFIGS = {
    "full (hold + lock + constraint)": {"BOOKING_HOLD": "1", "BOOKING_LOCK": "1"},
    "no hold (lock + constraint)": {"BOOKING_HOLD": "0", "BOOKING_LOCK": "1"},
    "no lock (hold + constraint)": {"BOOKING_HOLD": "1", "BOOKING_LOCK": "0"},
    "constraint only (baseline)": {"BOOKING_HOLD": "0", "BOOKING_LOCK": "0"},
}


def start_server(env):
    proc = subprocess.Popen(
        ["gunicorn", "config.wsgi:application", "-k", "gthread", "-w", "4", "--threads", "20", "-b", f"127.0.0.1:{PORT}", "--log-level", "error"],
        env={**os.environ, **env}, cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    )
    for _ in range(50):
        try:
            requests.post(f"{BASE}/slots/hold", json={}, timeout=1)
            return proc
        except requests.ConnectionError:
            time.sleep(0.2)
    raise RuntimeError("server did not start")


def one_run(n, use_hold, session_factory):
    doctor = Doctor.objects.create(name="Dr. E2")
    start = datetime(2027, 2, 1, 9, 0, tzinfo=timezone.utc).isoformat()
    barrier, results = threading.Barrier(n), []

    def worker(patient):
        s = session_factory()
        barrier.wait()
        t0 = time.perf_counter()
        hold_id, code = None, None
        if use_hold:
            r = s.post(f"{BASE}/slots/hold", json={"doctor_id": doctor.pk, "start": start, "patient_id": patient})
            code = r.status_code
            if code == 201:
                hold_id = r.json()["hold_id"]
        if not use_hold or code == 201:
            r = s.post(f"{BASE}/appointments", json={"doctor_id": doctor.pk, "start": start, "patient_id": patient, "hold_id": hold_id})
            code = r.status_code
        results.append((code, (time.perf_counter() - t0) * 1000))

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(n)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    rows = Appointment.objects.filter(doctor=doctor, status="booked").count()
    return rows, results


def p95(values):
    values = sorted(values)
    return values[int(0.95 * (len(values) - 1))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=10)
    ap.add_argument("--clients", type=int, default=100)
    ap.add_argument("--only", default="", help="run only the configurations whose name contains this text")
    a = ap.parse_args()
    report = {}
    for name, env in CONFIGS.items():
        if a.only not in name:
            continue
        proc = start_server(env)
        try:
            services.get_redis().flushdb()
            exact_one, latencies, codes5xx, ok201, c409, holds_left, bad_runs = 0, [], 0, 0, 0, 0, 0
            for _ in range(a.runs):
                rows, res = one_run(a.clients, env["BOOKING_HOLD"] == "1", requests.Session)
                exact_one += rows == 1
                latencies += [ms for _, ms in res]
                codes = [c for c, _ in res]
                codes5xx += sum(c >= 500 for c in codes)
                bad_runs += any(c >= 500 for c in codes)
                ok201 += codes.count(201)
                c409 += codes.count(409)
                holds_left += len(services.get_redis().keys("hold:*"))
                services.get_redis().flushdb()  # runs are independent
            report[name] = {
                "runs_with_exactly_one_appointment": f"{exact_one}/{a.runs}",
                "http_201": ok201, "http_409": c409, "http_5xx": codes5xx, "runs_with_5xx": bad_runs, "holds_left": holds_left,
                "p95_ms": round(p95(latencies), 1), "median_ms": round(statistics.median(latencies), 1),
                "max_ms": round(max(latencies), 1),
            }
        finally:
            proc.terminate(); proc.wait()
    print(json.dumps(report, indent=2))
    if a.only:
        return
    base = report["constraint only (baseline)"]["p95_ms"]
    full = report["full (hold + lock + constraint)"]["p95_ms"]
    print(f"\np95 added by hold + lock over the constraint alone: {round(full - base, 1)} ms")


if __name__ == "__main__":
    main()
