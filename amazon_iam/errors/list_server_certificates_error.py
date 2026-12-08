from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListServerCertificatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListServerCertificatesError:
    def map(self, status_code: int, content: bytes) -> ListServerCertificatesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_server_certificates_error_mapper: Final[
    ErrorMapper[ListServerCertificatesErrorBody]
] = _ListServerCertificatesError()
