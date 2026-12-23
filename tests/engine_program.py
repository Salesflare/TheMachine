"""The engine for the tests that drive it: ENGINE names a built one; else the pinned one when it was built from this
engine/; else it is built here when Rust is (CI gets Rust first)."""
import functools
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from machine.engine import release

ENGINE = Path(__file__).resolve().parent.parent / 'engine'
TOOLCHAIN = re.search(r'^channel = "(.+)"', (ENGINE / 'rust-toolchain.toml').read_text(), re.M)[1]


@functools.cache
def built():
    """Its path, or None without Rust."""
    if os.environ.get('ENGINE'):
        return os.environ['ENGINE']
    if release.pin()['source'] == release.source():
        try:
            found = release.install(Path(tempfile.gettempdir()) / f'the-machine-engine-tests-{os.getuid()}')
        except (OSError, RuntimeError):
            found = None  # not reachable from here: built
        if found:
            return str(found)
    cargo, env = shutil.which('cargo', path=os.environ.get('PATH', '') + os.pathsep + str(Path.home() / '.cargo/bin')), dict(os.environ)
    if not cargo and os.environ.get('GITHUB_ACTIONS') and os.name != 'nt':
        cargo = rust(env)
    if not cargo:
        return None
    ran = subprocess.run([cargo, 'build', '--release', '--locked', '--manifest-path', str(ENGINE / 'Cargo.toml')], cwd=ENGINE, env=env, capture_output=True, text=True, timeout=900)
    if ran.returncode:
        raise RuntimeError(ran.stderr[-3000:])
    subprocess.run([cargo, 'test', '--release', '--locked', '--manifest-path', str(ENGINE / 'Cargo.toml')], cwd=ENGINE, env=env, check=True, capture_output=True, timeout=900)
    return str(ENGINE / 'target/release/the-machine-engine')


def rust(env):
    """Rust for CI, once for all test files of a job, beside what it builds: on disk. In a test's home it was 0.8 GB, and
    on our runners that home is in memory (scripts/ci_memory_tmp.py), as much again for every file that asked."""
    import fcntl
    place = ENGINE / 'target/rust'
    place.mkdir(parents=True, exist_ok=True)
    env.update(RUSTUP_HOME=str(place / 'rustup'), CARGO_HOME=str(place / 'cargo'))
    with open(place / 'lock', 'w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not (place / 'ready').exists():
            subprocess.run('curl -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal --no-modify-path --default-toolchain ' + TOOLCHAIN, shell=True, check=True, capture_output=True, timeout=300,
                           env={**env, 'RUSTUP_UNPACK_RAM': str(220 * 2**20)})  # it takes 0.5 GB to unpack otherwise
            (place / 'ready').touch()
    return str(place / 'cargo/bin/cargo')
