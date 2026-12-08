from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSigningCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSigningCertificateError:
    def map(self, status_code: int, content: bytes) -> DeleteSigningCertificateErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_signing_certificate_error_mapper: Final[
    ErrorMapper[DeleteSigningCertificateErrorBody]
] = _DeleteSigningCertificateError()
