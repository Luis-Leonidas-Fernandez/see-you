"""Public CLI rejection checks; no synchronization or environment repair."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/setup_environment.py"


# Each probe executes the public __main__ CLI in a fresh subprocess. Only the
# interpreter/dependency boundary is controlled; the real lock and CLI are read.
CHECK_PROBE = r'''
import builtins
import importlib.metadata
import os
import runpy
import sys
from types import SimpleNamespace

script, case, platform, profile = sys.argv[1:]
sys.prefix = os.path.realpath(os.environ["UV_PROJECT_ENVIRONMENT"]) if case == "alias" else os.environ["UV_PROJECT_ENVIRONMENT"]
sys.version_info = (3, 13, 17) if case == "python" else (3, 13, 18)
sys.platform = platform
expected = "2.10.0" if platform == "darwin" else "2.10.0+" + profile
torch = SimpleNamespace(__version__="2.9.0" if case == "torch" else expected,
                        version=SimpleNamespace(cuda="12.8" if profile == "cu128" else None))
if case == "build":
    torch.version.cuda = None if profile == "cu128" else "12.8"
sys.modules["torch"] = torch
sys.modules["pytest"] = SimpleNamespace(__version__="9.0.1" if case == "pytest" else "9.0.2")
importlib.metadata.version = lambda name: "2.9.0" if case == "metadata" else expected
importlib.metadata.distributions = lambda: (
    [SimpleNamespace(metadata={"Name": "unexpected-package"}, version="1.0")]
    if case == "unexpected" else []
)
original_import = builtins.__import__
def controlled_import(name, *args, **kwargs):
    if name == "torch" and case in ("missing", "import", "runtime"):
        error = {"missing": ModuleNotFoundError, "import": ImportError,
                 "runtime": RuntimeError}[case]
        raise error("controlled Torch import failure")
    if name == "pytest" and case == "missing-pytest":
        raise ModuleNotFoundError("controlled pytest import failure")
    return original_import(name, *args, **kwargs)
builtins.__import__ = controlled_import
# Any accidental sync/repair subprocess is an observable failure, not a mock pass.
def forbid_process(event, args):
    if event == "subprocess.Popen":
        raise AssertionError("check must not launch subprocesses")
sys.addaudithook(forbid_process)
sys.argv = [script, "check", "--profile", profile]
runpy.run_path(script, run_name="__main__")
'''


class SetupTests(unittest.TestCase):
    def test_preflight_dependency_boundary(self):
        cases = {
            "python": "expected Python 3.13.18",
            "torch": "expected Torch {version}",
            "metadata": "expected Torch {version}",
            "pytest": "expected pytest 9.0.2",
            "build": "Torch build does not match declared profile",
            "missing": "controlled Torch import failure",
            "import": "controlled Torch import failure",
            "runtime": "controlled Torch import failure",
            "missing-pytest": "controlled pytest import failure",
            "unexpected": "installed package not in reviewed lock: unexpected-package==1.0",
            "valid": None,
        }
        for platform, profile in (("darwin", "cpu"), ("linux", "cpu"),
                                  ("win32", "cpu"), ("linux", "cu128"),
                                  ("win32", "cu128")):
            version = "2.10.0" if platform == "darwin" else "2.10.0+" + profile
            for case, error in cases.items():
                with self.subTest(platform=platform, profile=profile, case=case):
                    with tempfile.TemporaryDirectory() as directory:
                        sentinel = Path(directory) / "sentinel"
                        sentinel.write_bytes(b"unchanged")
                        before = sentinel.stat()
                        result = subprocess.run(
                            [sys.executable, "-B", "-c", CHECK_PROBE, str(SCRIPT),
                             case, platform, profile],
                            env={**os.environ, "UV_PROJECT_ENVIRONMENT": directory},
                            capture_output=True, text=True,
                        )
                        self.assertEqual(result.returncode, 1 if error else 0)
                        self.assertEqual(result.stderr,
                                         "error: " + error.format(version=version) + "\n"
                                         if error else "")
                        self.assertEqual(result.stdout, "" if error else
                                         f"Environment check passed: Python 3.13.18, Torch {version}, "
                                         f"pytest 9.0.2, profile {profile}\n")
                        self.assertEqual(sentinel.read_bytes(), b"unchanged")
                        self.assertEqual(sentinel.stat().st_mtime_ns, before.st_mtime_ns)
                        self.assertEqual(list(Path(directory).iterdir()), [sentinel])

    def test_setup_requires_approved_uv(self):
        probe = r'''
import os
import runpy
import shutil
import subprocess
import sys
script, case = sys.argv[1:]
shutil.which = lambda name: None if case == "missing" else "controlled-uv"
def version_only(command, **kwargs):
    if command != ["controlled-uv", "--version"]:
        raise AssertionError("unapproved uv must never sync")
    return subprocess.CompletedProcess(command, 0, "uv 0.13.0 (fixture)\\n", "")
subprocess.run = version_only
sys.argv = [script, "setup", "--profile", "cpu"]
runpy.run_path(script, run_name="__main__")
'''
        for case in ("missing", "wrong-version"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as directory:
                target = Path(directory) / "absent-environment"
                sentinel = Path(directory) / "sentinel"
                sentinel.write_bytes(b"unchanged")
                result = subprocess.run(
                    [sys.executable, "-B", "-c", probe, str(SCRIPT), case],
                    env={**os.environ, "UV_PROJECT_ENVIRONMENT": str(target)},
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, "")
                self.assertEqual(result.stderr, "error: uv 0.13.11 is required on PATH\n")
                self.assertFalse(target.exists())
                self.assertEqual(sentinel.read_bytes(), b"unchanged")
                self.assertEqual(list(Path(directory).iterdir()), [sentinel])

    def test_invalid_profiles_preserve_state(self):
        cases = [
            ([], "declare exactly one profile: --profile cpu or --profile cu128"),
            (["--profile", "cpu", "--profile", "cu128"],
             "declare exactly one profile: --profile cpu or --profile cu128"),
            (["--profile", "other"], "profile must be cpu or cu128"),
        ]
        if sys.platform == "darwin":
            cases.append((["--profile", "cu128"], "cu128 is not supported on macOS"))
        with tempfile.TemporaryDirectory() as directory:
            sentinel = Path(directory) / "sentinel"
            sentinel.write_text("unchanged")
            env = {**os.environ, "UV_PROJECT_ENVIRONMENT": directory}
            for action in ("setup", "check"):
                for args, error in cases:
                    with self.subTest(action=action, args=args):
                        result = subprocess.run(
                            [sys.executable, str(SCRIPT), action, *args],
                            env=env, capture_output=True, text=True,
                        )
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, "")
                        self.assertEqual(result.stderr, f"error: {error}\n")
                        self.assertEqual(sentinel.read_text(), "unchanged")
                        self.assertEqual(sorted(p.name for p in Path(directory).iterdir()),
                                         ["sentinel"])

    def test_check_accepts_symlink_environment(self):
        # Controlled physical interpreter prefix, not a real installed dependency check.
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "physical"
            target.mkdir()
            alias = Path(directory) / "alias"
            alias.symlink_to(target, target_is_directory=True)
            result = subprocess.run(
                [sys.executable, "-B", "-c", CHECK_PROBE, str(SCRIPT),
                 "alias", "darwin", "cpu"],
                env={**os.environ, "UV_PROJECT_ENVIRONMENT": str(alias)},
                capture_output=True, text=True,
            )
            self.assertEqual((result.returncode, result.stdout, result.stderr),
                             (0, "Environment check passed: Python 3.13.18, Torch 2.10.0, "
                              "pytest 9.0.2, profile cpu\n", ""))
            self.assertEqual(list(target.iterdir()), [])

    def test_existing_environment_is_not_synced(self):
        with tempfile.TemporaryDirectory() as directory:
            sentinel = Path(directory) / "sentinel"
            sentinel.write_text("unchanged")
            before = (hashlib.sha256(sentinel.read_bytes()).hexdigest(),
                      sentinel.stat().st_mtime_ns)
            with tempfile.TemporaryDirectory() as aliases:
                alias = Path(aliases) / "environment"
                alias.symlink_to(directory, target_is_directory=True)
                for target in (directory, str(alias)):
                    with self.subTest(target=target):
                        result = subprocess.run(
                            [sys.executable, str(SCRIPT), "setup", "--profile", "cpu"],
                            env={**os.environ, "UV_PROJECT_ENVIRONMENT": target},
                            capture_output=True, text=True,
                        )
                        self.assertEqual(result.returncode, 1)
                        self.assertEqual(result.stdout, "")
                        self.assertEqual(result.stderr,
                                         "error: environment already exists; inspect it and use check, "
                                         "or choose a new isolated path\n")
                        self.assertEqual(sentinel.read_text(), "unchanged")
                        self.assertEqual((hashlib.sha256(sentinel.read_bytes()).hexdigest(),
                                          sentinel.stat().st_mtime_ns), before)
                        self.assertEqual(list(Path(directory).iterdir()), [sentinel])

    def test_help(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--help"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertIn("check never syncs or repairs", " ".join(result.stdout.split()))

    def test_wrong_environment_is_not_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "check", "--profile", "cpu"],
                env={**os.environ, "UV_PROJECT_ENVIRONMENT": directory},
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stdout, "")
            self.assertEqual(result.stderr, "error: run check in the intended project environment\n")
            self.assertEqual(list(Path(directory).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
