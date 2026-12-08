import pytest
from fastapi import HTTPException

from app.storage import MAX_RECORD_BYTES, validate_upload


def test_accepts_matching_pdf_upload():
    suffix, magic = validate_upload("report.pdf", "application/pdf", 2048)
    assert suffix == ".pdf"
    assert magic == b"%PDF-"


def test_rejects_mismatched_file_extension_and_mime():
    with pytest.raises(HTTPException) as error:
        validate_upload("report.pdf", "image/png", 2048)
    assert error.value.status_code == 415


def test_rejects_files_over_ten_megabytes():
    with pytest.raises(HTTPException) as error:
        validate_upload("scan.png", "image/png", MAX_RECORD_BYTES + 1)
    assert error.value.status_code == 413


def test_rejects_empty_files():
    with pytest.raises(HTTPException) as error:
        validate_upload("scan.png", "image/png", 0)
    assert error.value.status_code == 413
