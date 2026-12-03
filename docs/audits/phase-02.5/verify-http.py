"""Editable-checkout smoke test with a real loopback server and isolated data."""

import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

import httpx2
from PIL import Image
from publisher.demo import SEED

with TemporaryDirectory(prefix="noema-p02-http-") as run:
    scratch = Path(run)
    root = scratch / "isolated-demo"
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    addr = f"http://127.0.0.1:{port}"
    env = dict(
        os.environ,
        NOEMA_ENV="local",
        BACKEND_HOST="127.0.0.1",
        BACKEND_PORT=str(port),
        LOCAL_CATALOG_PATH=str(root / "catalog.json"),
        LOCAL_MEDIA_ROOT=str(root / "media"),
        PUBLIC_MEDIA_BASE_URL=f"{addr}/media",
        PUBLISHER_API_BASE_URL=f"{addr}/v1",
        PYTHONUTF8="1",
        NOEMA_LOG_FORMAT="json",
    )
    scripts = Path(sys.executable).parent
    publisher = scripts / ("noema-publish.exe" if sys.platform == "win32" else "noema-publish")
    demo = scripts / ("noema-demo.exe" if sys.platform == "win32" else "noema-demo")

    def cli(*args):
        output = subprocess.run(  # noqa: S603
            args,
            check=False,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=150,
        )
        print(output.stdout, end="")
        assert output.returncode == 0, output.stderr

    with (
        (scratch / "server.log").open("w+b") as log,
        httpx2.Client(base_url=addr, timeout=5, trust_env=False) as client,
    ):
        server = subprocess.Popen(  # noqa: S603
            [sys.executable, "-m", "app"], env=env, stdout=log, stderr=subprocess.STDOUT
        )
        try:
            for _ in range(80):
                try:
                    if client.get("/health/live").status_code == 200:
                        break
                except httpx2.ConnectError:
                    if server.poll() is not None:
                        break
                time.sleep(0.1)

            def check(path, status=200, **opts):
                result = client.get(path, **opts)
                assert result.status_code == status, (path, result.status_code)
                print(f"GET {result.request.url.path} -> {status}")
                return result

            assert check("/health/ready").json() == {"status": "ready"}
            assert check("/v1/episodes").json()["total"] == 0
            check("/docs")
            check("/_docs/assets/swagger-ui-bundle.js")
            assert check("/openapi.json").json()["openapi"].startswith("3.1.")
            pid = server.pid
            cli(str(demo), "--output", str(root))
            assert check("/health/ready").json() == {"status": "ready"}
            sanctuary = check("/v1/sanctuary").json()
            assert sanctuary["featured_episode"]["slug"] == "habiter-le-temps-present"
            episode = check("/v1/episodes/habiter-le-temps-present").json()["episode"]
            catalog_response = check("/v1/episodes")
            assert catalog_response.json()["total"] == 5
            assert not check(
                "/v1/episodes",
                304,
                headers={
                    "If-None-Match": catalog_response.headers["etag"],
                },
            ).content
            assert len(check("/v1/themes").json()["themes"]) == 4
            assert any(
                e["slug"] == "la-memoire-et-l-oubli-fecond"
                for e in check("/v1/search", params={"q": "MEMOIRE"}).json()["episodes"]
            )
            audio = check(episode["audio_url"], 206, headers={"Range": "bytes=0-1023"})
            total = (root / "media" / episode["audio_url"].split("/media/")[1]).stat().st_size
            assert audio.headers["content-range"] == f"bytes 0-1023/{total}"
            assert (
                audio.headers["content-length"] == "1024"
                and audio.headers["accept-ranges"] == "bytes"
            )
            print(
                "Range headers:",
                audio.headers["content-range"],
                audio.headers["content-length"],
                audio.headers["accept-ranges"],
            )
            head = client.head(episode["audio_url"], headers={"Range": "bytes=0-1023"})
            assert head.status_code == 200 and head.content == b""
            print("HEAD audio -> 200")
            assert not check(
                episode["audio_url"],
                304,
                headers={
                    "If-None-Match": audio.headers["etag"],
                    "Range": "bytes=0-1023",
                },
            ).content
            with client.stream("GET", episode["audio_url"]) as interrupted:
                assert interrupted.status_code == 200
                assert next(interrupted.iter_bytes(chunk_size=1024))
            check("/health/ready")
            unpublished = root / "media" / "audio" / "interne" / "v1" / "episode.m4a"
            unpublished.parent.mkdir(parents=True)
            copyfile(root / "media" / episode["audio_url"].split("/media/")[1], unpublished)
            check("/media/audio/interne/v1/episode.m4a", 404)
            cover = check(episode["cover_url"])
            from io import BytesIO

            with Image.open(BytesIO(cover.content)) as image:
                assert cover.headers["content-type"] == "image/webp"
                assert image.format == "WEBP" and image.size == (800, 800) and not image.getexif()
            assert server.pid == pid and server.poll() is None
            print(f"Uvicorn PID {pid}: unchanged from empty to five episodes")
            before = (root / "catalog.json").read_bytes()
            cli(str(publisher), "seed-themes", str(SEED / "themes.yaml"))
            assert (root / "catalog.json").read_bytes() == before

            editor = scratch / "Recette éditeur"
            editor.mkdir()
            reference = root / "sources" / "habiter-le-temps-present"
            copyfile(reference / "audio.wav", editor / "audio.wav")
            copyfile(reference / "cover.png", editor / "cover.png")
            from publisher.validator import load_document

            metadata = json.loads(load_document(reference / "episode.yaml"))
            metadata.update(slug="recette-editoriale", number=6, is_featured=False)
            (editor / "episode.json").write_text(json.dumps(metadata), encoding="utf-8")
            cli(str(publisher), "validate", str(editor))
            cli(str(publisher), "publish", str(editor), "--dry-run")
            assert (root / "catalog.json").read_bytes() == before
            check("/v1/episodes/recette-editoriale", 404)
            cli(str(publisher), "publish", str(editor))
            check("/v1/episodes/recette-editoriale")
            assert check("/v1/episodes").json()["total"] == 6
            assert server.pid == pid and server.poll() is None
        except Exception:
            log.seek(0)
            print(log.read().decode("utf-8", errors="replace"), file=sys.stderr)
            raise
        finally:
            server.terminate()
            server.wait(timeout=10)
