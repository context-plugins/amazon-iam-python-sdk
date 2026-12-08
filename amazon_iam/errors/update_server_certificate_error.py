from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateServerCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateServerCertificateError:
    def map(self, status_code: int, content: bytes) -> UpdateServerCertificateErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_server_certificate_error_mapper: Final[
    ErrorMapper[UpdateServerCertificateErrorBody]
] = _UpdateServerCertificateError()
