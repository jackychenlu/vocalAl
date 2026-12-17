import hashlib
import ssl
import zipfile
from pathlib import Path

import pytest

from services.download_integrity import (
    safe_extract_zip,
    sha256_of,
    verified_ssl_context,
    verify_sha256,
)


def test_ssl_context_verifies_certificates():
    ctx = verified_ssl_context()
    assert ctx.verify_mode == ssl.CERT_REQUIRED
    assert ctx.check_hostname is True


def test_sha256_roundtrip(tmp_path: Path):
    f = tmp_path / "a.bin"
    f.write_bytes(b"hello")
    expected = hashlib.sha256(b"hello").hexdigest()
    assert sha256_of(f) == expected
    assert verify_sha256(f, expected.upper())
    assert not verify_sha256(f, "0" * 64)


def test_safe_extract_rejects_zip_slip(tmp_path: Path):
    evil = tmp_path / "evil.zip"
    with zipfile.ZipFile(evil, "w") as zf:
        zf.writestr("../escape.txt", "x")
    with pytest.raises(ValueError):
        safe_extract_zip(evil, tmp_path / "out")
    assert not (tmp_path / "escape.txt").exists()


def test_safe_extract_normal(tmp_path: Path):
    good = tmp_path / "good.zip"
    with zipfile.ZipFile(good, "w") as zf:
        zf.writestr("sub/file.txt", "ok")
    safe_extract_zip(good, tmp_path / "out")
    assert (tmp_path / "out/sub/file.txt").read_text() == "ok"
