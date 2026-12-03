import uvicorn

from app.core.config import Settings
from app.main import create_app


def main() -> None:
    settings = Settings()
    uvicorn.run(
        create_app(settings),
        host=settings.backend_host,
        port=settings.backend_port,
        access_log=False,
        proxy_headers=False,
    )


if __name__ == "__main__":
    main()
