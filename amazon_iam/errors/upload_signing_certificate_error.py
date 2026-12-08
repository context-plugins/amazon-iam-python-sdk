from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UploadSigningCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UploadSigningCertificateError:
    def map(self, status_code: int, content: bytes) -> UploadSigningCertificateErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


upload_signing_certificate_error_mapper: Final[
    ErrorMapper[UploadSigningCertificateErrorBody]
] = _UploadSigningCertificateError()
