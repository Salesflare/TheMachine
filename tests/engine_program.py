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
    cargo = shutil.which('cargo', path=os.environ.get('PATH', '') + os.pathsep + str(Path.home() / '.cargo/bin'))
    if not cargo and os.environ.get('GITHUB_ACTIONS') and os.name != 'nt':
        subprocess.run('curl -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal --no-modify-path --default-toolchain ' + TOOLCHAIN, shell=True, check=True, capture_output=True, timeout=300)
        cargo = str(Path.home() / '.cargo/bin/cargo')
    if not cargo:
        return None
    ran = subprocess.run([cargo, 'build', '--release', '--locked', '--manifest-path', str(ENGINE / 'Cargo.toml')], cwd=ENGINE, capture_output=True, text=True, timeout=900)
    if ran.returncode:
        raise RuntimeError(ran.stderr[-3000:])
    subprocess.run([cargo, 'test', '--release', '--locked', '--manifest-path', str(ENGINE / 'Cargo.toml')], cwd=ENGINE, check=True, capture_output=True, timeout=900)
    return str(ENGINE / 'target/release/the-machine-engine')
