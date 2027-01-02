"""Explicit setup and non-repairing environment checks; see --help."""
import argparse
import importlib.metadata
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]


def environment() -> Path:
    """Match uv's explicitly configured environment, otherwise local .venv."""
    path = Path(os.environ.get("UV_PROJECT_ENVIRONMENT", ".venv"))
    return (ROOT / path).absolute()


def check(profile: str) -> None:
    """Validate interpreter, dependency inventory and Torch build without sync."""
    if Path(sys.prefix).resolve() != environment().resolve() or sys.prefix == sys.base_prefix:
        raise ValueError("run check in the intended project environment")
    if sys.version_info[:3] != (3, 13, 18):
        raise ValueError("expected Python 3.13.18")
    with (ROOT / "uv.lock").open("rb") as stream:
        lock = tomllib.load(stream)
    locked = {}
    for package in lock["package"]:
        locked.setdefault(package["name"], set()).add(package["version"])
    for distribution in importlib.metadata.distributions():
        name = distribution.metadata["Name"].lower().replace("_", "-")
        if distribution.version not in locked.get(name, set()):
            raise ValueError(f"installed package not in reviewed lock: {name}=={distribution.version}")
    import pytest
    import torch

    expected = "2.10.0" if sys.platform == "darwin" else f"2.10.0+{profile}"
    if torch.__version__ != expected or importlib.metadata.version("torch") != expected:
        raise ValueError(f"expected Torch {expected}")
    cuda = "12.8" if profile == "cu128" else None
    if torch.version.cuda != cuda:
        raise ValueError("Torch build does not match declared profile")
    if pytest.__version__ != "9.0.2":
        raise ValueError("expected pytest 9.0.2")
    print(f"Environment check passed: Python 3.13.18, Torch {expected}, pytest 9.0.2, profile {profile}")


def main() -> int:
    """Require one declared profile before any side effect."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("setup", "check"),
                        help="setup syncs a NEW environment; check never syncs or repairs")
    parser.add_argument("--profile", action="append", metavar="cpu|cu128",
                        help="required exactly once; cu128 is rejected on macOS")
    args = parser.parse_args()
    error = None
    if not args.profile or len(args.profile) != 1:
        error = "declare exactly one profile: --profile cpu or --profile cu128"
    elif args.profile[0] not in ("cpu", "cu128"):
        error = "profile must be cpu or cu128"
    elif args.profile[0] == "cu128" and sys.platform == "darwin":
        error = "cu128 is not supported on macOS"
    if error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    profile = args.profile[0]
    try:
        if args.action == "check":
            check(profile)
            return 0
        if environment().exists():
            raise ValueError("environment already exists; inspect it and use check, or choose a new isolated path")
        uv = shutil.which("uv")
        if not uv:
            raise ValueError("uv 0.13.11 is required on PATH")
        version = subprocess.run([uv, "--version"], capture_output=True, text=True, check=True)
        if not version.stdout.startswith("uv 0.13.11 "):
            raise ValueError("uv 0.13.11 is required on PATH")
        subprocess.run([uv, "sync", "--locked", "--extra", profile, "--group", "dev"],
                       cwd=ROOT, check=True)
        return subprocess.run([uv, "run", "--locked", "--no-sync", "python",
                               str(Path(__file__).resolve()), "check", "--profile", profile],
                              cwd=ROOT).returncode
    except (ValueError, OSError, ImportError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
