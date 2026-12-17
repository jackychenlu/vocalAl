"""Download integrity helpers (stdlib only, unit-testable without a GUI)."""
from __future__ import annotations

import hashlib
import ssl
import zipfile
from pathlib import Path


def verified_ssl_context() -> ssl.SSLContext:
    """TLS context with certificate and hostname verification enabled."""
    return ssl.create_default_context()


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_sha256(path: Path, expected: str) -> bool:
    return sha256_of(path).lower() == expected.strip().lower()


def safe_extract_zip(zip_path: Path, dest_dir: Path) -> None:
    """Extract a zip, refusing entries that escape dest_dir (zip-slip)."""
    dest = dest_dir.resolve()
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "r") as zf:
        for member in zf.infolist():
            target = (dest / member.filename).resolve()
            if target != dest and dest not in target.parents:
                raise ValueError(f"unsafe zip entry: {member.filename!r}")
        zf.extractall(dest)
