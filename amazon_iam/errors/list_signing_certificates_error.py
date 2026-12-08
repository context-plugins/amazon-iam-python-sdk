from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSigningCertificatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSigningCertificatesError:
    def map(self, status_code: int, content: bytes) -> ListSigningCertificatesErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_signing_certificates_error_mapper: Final[
    ErrorMapper[ListSigningCertificatesErrorBody]
] = _ListSigningCertificatesError()
