"""Stops if any registered file differs from the archive on OSF."""
import hashlib, sys
def check(d):
    for l in (d/'SHA256.txt').read_text().splitlines():
        h, f = l.split(maxsplit=1); f = f.lstrip('*')
        if hashlib.sha256((d/f).read_bytes()).hexdigest() != h: sys.exit(f'STOP: {f} is not the registered file')
