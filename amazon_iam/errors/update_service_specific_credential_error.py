from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateServiceSpecificCredentialErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateServiceSpecificCredentialError:
    def map(self, status_code: int, content: bytes) -> UpdateServiceSpecificCredentialErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_service_specific_credential_error_mapper: Final[
    ErrorMapper[UpdateServiceSpecificCredentialErrorBody]
] = _UpdateServiceSpecificCredentialError()
