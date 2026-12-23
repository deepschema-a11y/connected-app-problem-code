"""token_store.py - atomic, locked storage for a rotating refresh token (POSIX)."""
import contextlib
import fcntl
import os
import tempfile

@contextlib.contextmanager
def locked(path):
    with open(path + ".lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)

def save(path, value):
    folder = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=folder)
    try:
        os.write(fd, value.encode())
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp, path)

def refresh(path, exchange):
    """exchange(old) must return (access_token, new_refresh_token)."""
    with locked(path):
        with open(path) as f:
            old = f.read().strip()
        access, new = exchange(old)
        if new and new != old:
            save(path, new)
        return access
