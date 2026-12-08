from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateServiceSpecificCredentialErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateServiceSpecificCredentialError:
    def map(self, status_code: int, content: bytes) -> CreateServiceSpecificCredentialErrorBody:
        match status_code:
            case 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_service_specific_credential_error_mapper: Final[
    ErrorMapper[CreateServiceSpecificCredentialErrorBody]
] = _CreateServiceSpecificCredentialError()
