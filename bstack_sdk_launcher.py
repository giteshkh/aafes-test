"""
bstack_sdk_launcher.py
======================
Windows-friendly launcher for the BrowserStack SDK, so PyCharm can run/debug it.

Why: on macOS/Linux pip installs `browserstack-sdk` as a plain Python script in
.venv/bin, so a PyCharm "Python" run configuration can point straight at it.
On Windows pip installs `.venv\\Scripts\\browserstack-sdk.exe` (a compiled launcher)
which PyCharm cannot run as a Python script, and the package has no __main__.py,
so `python -m browserstack_sdk` is not an option either.

Use this file as the *Script path* instead (works on every OS), with
Script parameters:  pytest -s $FilePath$

The `if __name__ == "__main__":` guard is REQUIRED: the SDK starts pytest in a
separate worker process that re-imports this file. Without the guard each worker
would start the SDK again and crash before any test runs.
"""
import os
import sys
from importlib.metadata import entry_points

# Load .env (absolute path, independent of the working directory) so the yml's ${VAR} placeholders
# resolve, then default the build/session metadata. Without a default the SDK shows the literal
# text "${BUILD_NUMBER}" in the dashboard build name when a variable is not defined.
try:
    from dotenv import load_dotenv
    load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"),
                override=False)
except ImportError:
    pass

_platform = os.environ.get("PlatformType", "android")
for _name, _default in (
    ("BUILD_NUMBER", "1"),
    ("BUILD_NAME", "MEA | Wikipedia | " + _platform),
    ("SESSION_NAME", "test_wikipedia_sample"),
):
    if not os.environ.get(_name):
        os.environ[_name] = _default


def main():
    eps = entry_points()
    eps = eps.select(group="console_scripts") if hasattr(eps, "select") else eps.get("console_scripts", [])
    sys.argv[0] = "browserstack-sdk"
    return next(e for e in eps if e.name == "browserstack-sdk").load()()


if __name__ == "__main__":
    sys.exit(main())
