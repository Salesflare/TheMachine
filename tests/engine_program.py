"""The engine for the tests that drive it: ENGINE names a built one; else it is built here when Rust is (CI gets Rust first)."""
import functools
import os
import shutil
import subprocess
from pathlib import Path

ENGINE = Path(__file__).resolve().parent.parent / 'engine'
TOOLCHAIN = '1.100.1'


@functools.cache
def built():
    """Its path, or None without Rust."""
    if os.environ.get('ENGINE'):
        return os.environ['ENGINE']
    cargo = shutil.which('cargo', path=os.environ.get('PATH', '') + os.pathsep + str(Path.home() / '.cargo/bin'))
    if not cargo and os.environ.get('GITHUB_ACTIONS') and os.name != 'nt':
        subprocess.run('curl -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal --no-modify-path --default-toolchain ' + TOOLCHAIN, shell=True, check=True, capture_output=True, timeout=300)
        cargo = str(Path.home() / '.cargo/bin/cargo')
    if not cargo:
        return None
    ran = subprocess.run([cargo, 'build', '--release', '--locked', '--manifest-path', str(ENGINE / 'Cargo.toml')], capture_output=True, text=True, timeout=900)
    if ran.returncode:
        raise RuntimeError(ran.stderr[-3000:])
    subprocess.run([cargo, 'test', '--release', '--locked', '--manifest-path', str(ENGINE / 'Cargo.toml')], check=True, capture_output=True, timeout=900)
    return str(ENGINE / 'target/release/the-machine-engine')
