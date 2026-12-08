from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UploadServerCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UploadServerCertificateError:
    def map(self, status_code: int, content: bytes) -> UploadServerCertificateErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


upload_server_certificate_error_mapper: Final[
    ErrorMapper[UploadServerCertificateErrorBody]
] = _UploadServerCertificateError()
