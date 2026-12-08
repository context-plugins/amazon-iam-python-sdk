from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResetServiceSpecificCredentialErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResetServiceSpecificCredentialError:
    def map(self, status_code: int, content: bytes) -> ResetServiceSpecificCredentialErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reset_service_specific_credential_error_mapper: Final[
    ErrorMapper[ResetServiceSpecificCredentialErrorBody]
] = _ResetServiceSpecificCredentialError()
