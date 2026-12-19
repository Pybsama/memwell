"""Command line entry point: ``memwell serve``."""

from __future__ import annotations

import argparse
import os

from memwell import __version__


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="memwell", description="Self-hosted agent memory server")
    parser.add_argument("--version", action="version", version=f"memwell {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    serve = sub.add_parser("serve", help="run the HTTP server")
    serve.add_argument("--host", help="bind address (default: MEMWELL_HOST or 127.0.0.1)")
    serve.add_argument("--port", type=int, help="port (default: MEMWELL_PORT or 8000)")
    serve.add_argument(
        "--data-dir", help="where data is stored (default: MEMWELL_DATA_DIR or ./data)"
    )

    args = parser.parse_args(argv)

    if args.command == "serve":
        import uvicorn

        from memwell.config import Settings
        from memwell.server import create_app

        if args.data_dir:
            os.environ["MEMWELL_DATA_DIR"] = args.data_dir
        settings = Settings.from_env()
        uvicorn.run(
            create_app(settings),
            host=args.host or settings.host,
            port=args.port or settings.port,
        )


if __name__ == "__main__":
    main()
