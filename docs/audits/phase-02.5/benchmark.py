"""Reproducible loopback benchmark; run via the backend project with --with psutil."""

import argparse
import json
import math
import os
import socket
import statistics
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event, Thread

import httpx2 as httpx
import psutil

AUDIO_KEY = "audio/mesure/v1/episode.m4a"
SIZE_MIB = 64
RUNS = 24
ROUTES = {
    "episodes": "/v1/episodes?limit=20",
    "sanctuary": "/v1/sanctuary",
    "search": "/v1/search?q=MEMOIRE",
    "search_miss": "/v1/search?q=termeabsent",
}


def write_fixture(directory: Path, count: int) -> int:
    directory.mkdir()
    fixture = {
        "themes": [
            {
                "id": "test",
                "slug": "test",
                "name": "Test",
                "description": "Thème de mesure",
                "sort_order": 0,
            }
        ],
        "episodes": [
            {
                "id": f"m-{index:05}",
                "slug": f"mesure-{index:05}",
                "number": index,
                "title": f"Épisode {index}",
                "summary": "Mesure de la mémoire et de la durée.",
                "argument": "Texte éditorial de synthèse. " * 8,
                "speaker": "Voix de référence",
                "theme_id": "test",
                "concepts": ["Mémoire", "Temps"],
                "questions": ["Comment mesurer ?"],
                "cover_alt": "Couverture de mesure",
                "published_at": "2026-12-01T08:00:00Z",
                "status": "published",
                "duration_seconds": 1800,
                "audio_key": AUDIO_KEY,
                "cover_key": "covers/mesure/v1/cover.webp",
                "audio_mime_type": "audio/mp4",
                "audio_size_bytes": SIZE_MIB * 1024**2,
            }
            for index in range(1, count + 1)
        ],
    }
    catalog = directory / "catalog.json"
    catalog.write_text(json.dumps(fixture, ensure_ascii=False), encoding="utf-8")
    audio = directory / "media" / AUDIO_KEY
    audio.parent.mkdir(parents=True)
    with audio.open("wb") as media:
        media.write(b"\x00\x00\x00\x18ftypM4A ")
        media.truncate(SIZE_MIB * 1024**2)
    return catalog.stat().st_size


def metrics(values: list[float]) -> dict[str, float]:
    ordered = sorted(values)
    return {
        "p50_ms": round(statistics.median(ordered), 2),
        "p95_ms": round(ordered[math.ceil(len(ordered) * 0.95) - 1], 2),
    }


def measure(directory: Path, count: int) -> dict[str, object]:
    catalog_bytes = write_fixture(directory, count)
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    base = f"http://127.0.0.1:{port}"
    env = dict(
        os.environ,
        BACKEND_HOST="127.0.0.1",
        BACKEND_PORT=str(port),
        NOEMA_ENV="local",
        LOCAL_CATALOG_PATH=str(directory / "catalog.json"),
        LOCAL_MEDIA_ROOT=str(directory / "media"),
        NOEMA_LOG_LEVEL="WARNING",
        PUBLIC_MEDIA_BASE_URL=f"{base}/media",
        CATALOG_REQUESTS_PER_MINUTE="5000",
        CORS_ALLOWED_ORIGINS="",
    )
    with (
        (directory / "uvicorn.log").open("w+b") as log,
        httpx.Client(
            base_url=base,
            timeout=20,
            trust_env=False,
        ) as client,
    ):
        # Fixed Python entry point with a private synthetic fixture and a loopback bind.
        server = subprocess.Popen(  # noqa: S603
            [sys.executable, "-m", "app"],
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
        )
        stop = Event()
        process = psutil.Process(server.pid)
        rss_samples: list[int] = []

        def sample_rss() -> None:
            while not stop.wait(0.01):
                rss_samples.append(process.memory_info().rss)

        monitor = Thread(target=sample_rss, daemon=True)
        try:
            for _ in range(100):
                try:
                    assert client.get("/health/live").status_code == 200
                    break
                except (httpx.ConnectError, AssertionError):
                    if server.poll() is not None:
                        break
                    time.sleep(0.05)
            assert client.get("/health/ready").status_code == 200
            # Windows' virtual-environment redirector can be a wrapper process.
            workers = [process, *process.children(recursive=True)]
            process = max(workers, key=lambda worker: worker.memory_info().rss)
            baseline_rss = process.memory_info().rss
            cpu_start = sum(process.cpu_times()[:2])
            io_start = process.io_counters().read_bytes
            monitor.start()

            def call(path: str, **options) -> float:
                started = time.perf_counter()
                response = client.get(path, **options)
                assert response.status_code in (200, 206, 304), response.status_code
                return (time.perf_counter() - started) * 1000

            sequential = {
                name: metrics([call(path) for _ in range(RUNS)]) for name, path in ROUTES.items()
            }
            tag = client.get(ROUTES["episodes"]).headers["etag"]
            revalidated = metrics(
                [call(ROUTES["episodes"], headers={"If-None-Match": tag}) for _ in range(RUNS)]
            )
            with ThreadPoolExecutor(4) as pool:
                concurrent = metrics(list(pool.map(call, list(ROUTES.values()) * 12)))
            audio_url = f"/media/{AUDIO_KEY}"
            audio_range = metrics(
                [call(audio_url, headers={"Range": "bytes=0-1023"}) for _ in range(RUNS)]
            )
            started = time.perf_counter()
            with client.stream("GET", audio_url) as response:
                assert response.status_code == 200
                length = sum(len(chunk) for chunk in response.iter_bytes(chunk_size=65536))
            streaming_seconds = time.perf_counter() - started
            assert length == SIZE_MIB * 1024**2
            return {
                "episodes": count,
                "catalog_bytes": catalog_bytes,
                "sequential": sequential,
                "conditional": revalidated,
                "mixed_concurrency_4": concurrent,
                "range_1024": audio_range,
                "stream_64_mib_per_second": round(SIZE_MIB / streaming_seconds, 1),
                "cpu_seconds": round(sum(process.cpu_times()[:2]) - cpu_start, 2),
                "io_read_bytes": process.io_counters().read_bytes - io_start,
                "initial_rss_mib": round(baseline_rss / 1024**2, 1),
                "peak_sample_rss_mib": round(max([baseline_rss, *rss_samples]) / 1024**2, 1),
            }
        except Exception:
            log.seek(0)
            print(log.read().decode("utf-8", errors="replace"), file=sys.stderr)
            raise
        finally:
            stop.set()
            if monitor.ident is not None:
                monitor.join()
            server.terminate()
            server.wait(timeout=10)


def measure_publisher(directory: Path) -> dict[str, object]:
    root = directory / "publisher"
    env = dict(os.environ, NOEMA_ENV="local", PYTHONUTF8="1")
    launcher = "from publisher.demo import main; main()"
    timings: dict[int, tuple[float, int]] = {}
    peak = 0
    started = time.perf_counter()
    with (directory / "publisher.log").open("w+b") as log:
        # Fixed installed entry point and a nonexistent destination in our temporary directory.
        process = subprocess.Popen(  # noqa: S603
            [sys.executable, "-c", launcher, "--output", str(root)],
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
        )
        parent = psutil.Process(process.pid)
        try:
            while process.poll() is None:
                if time.perf_counter() - started > 180:
                    raise TimeoutError("La démonstration n'a pas terminé dans le temps imparti.")
                memory = 0
                try:
                    workers = [parent, *parent.children(recursive=True)]
                except psutil.NoSuchProcess:
                    process.wait(timeout=5)
                    break
                for worker in workers:
                    try:
                        memory += worker.memory_info().rss
                        timings[worker.pid] = (
                            sum(worker.cpu_times()[:2]),
                            worker.io_counters().read_bytes,
                        )
                    except psutil.NoSuchProcess:
                        continue
                peak = max(peak, memory)
                time.sleep(0.01)
            log.seek(0)
            diagnostics = log.read().decode("utf-8", errors="replace")
            if process.returncode:
                raise RuntimeError(diagnostics)
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=10)
    catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    return {
        "episodes": len(catalog["episodes"]),
        "seconds": round(time.perf_counter() - started, 2),
        "cpu_seconds_sampled": round(sum(t[0] for t in timings.values()), 2),
        "read_bytes_sampled": sum(t[1] for t in timings.values()),
        "process_tree_peak_rss_mib": round(peak / 1024**2, 1),
        "published_bytes": sum(
            path.stat().st_size for path in (root / "media").rglob("*") if path.is_file()
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=(100, 1000, 10000))
    parser.add_argument("--publisher", action="store_true")
    args = parser.parse_args()
    print(
        json.dumps(
            {
                "python": sys.version.split()[0],
                "psutil": psutil.__version__,
                "runs": RUNS,
                "concurrency": 4,
            }
        )
    )
    with TemporaryDirectory(prefix="noema-benchmark-") as directory:
        if args.publisher:
            print(json.dumps(measure_publisher(Path(directory))), flush=True)
            return
        for count in args.sizes:
            print(json.dumps(measure(Path(directory) / str(count), count)), flush=True)


if __name__ == "__main__":
    main()
