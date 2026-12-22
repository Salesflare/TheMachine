# The portable core (experiment)

On branch `core-portable`, used by nothing. One Rust source (`kernel/`: name folding, 8-bit vector scoring, stream S's
`nearest`) behind five fronts, to see what building, shipping and calling it costs on every platform.

| Folder | Front |
|---|---|
| `python/` | a Python module (PyO3, one file for Python 3.12 and later) |
| `program/` | a program of its own, over stdin and stdout |
| `mobile/` | Swift and Kotlin (UniFFI) |
| `web/` | the dashboard's page (WebAssembly) |

Run it again:

- **Linux:** `docker run --rm -v "$PWD:/src" -w /src quay.io/pypa/manylinux_2_28_x86_64 bash core/try/linux.sh`
- **Page:** `bash core/try/web.sh` (Rust and Node)
- **Android, Windows, Mac and iPhone:** push the branch to `core-build/android`, `core-build/windows` or `core-build/mac`
  (`.github/workflows/core.yml`).

Every front is checked against the app's own Python: `bench/border.py` calls `machine/folding.py` and `embeddings.py`
themselves, and `try/expected.py` prints the numbers the Swift, Kotlin and JavaScript tests must find.
