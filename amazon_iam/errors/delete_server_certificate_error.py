from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteServerCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteServerCertificateError:
    def map(self, status_code: int, content: bytes) -> DeleteServerCertificateErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_server_certificate_error_mapper: Final[
    ErrorMapper[DeleteServerCertificateErrorBody]
] = _DeleteServerCertificateError()
