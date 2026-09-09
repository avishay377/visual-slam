"""Module entrypoint for ``python -m stereo_slam``."""

from .cli import main


if __name__ == "__main__":
    raise SystemExit(main())

