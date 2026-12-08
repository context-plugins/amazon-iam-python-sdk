from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TagServerCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TagServerCertificateError:
    def map(self, status_code: int, content: bytes) -> TagServerCertificateErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tag_server_certificate_error_mapper: Final[ErrorMapper[TagServerCertificateErrorBody]] = _TagServerCertificateError()
