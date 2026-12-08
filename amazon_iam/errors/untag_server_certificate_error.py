from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagServerCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagServerCertificateError:
    def map(self, status_code: int, content: bytes) -> UntagServerCertificateErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_server_certificate_error_mapper: Final[
    ErrorMapper[UntagServerCertificateErrorBody]
] = _UntagServerCertificateError()
