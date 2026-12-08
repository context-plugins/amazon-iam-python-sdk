from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteServiceSpecificCredentialErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteServiceSpecificCredentialError:
    def map(self, status_code: int, content: bytes) -> DeleteServiceSpecificCredentialErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_service_specific_credential_error_mapper: Final[
    ErrorMapper[DeleteServiceSpecificCredentialErrorBody]
] = _DeleteServiceSpecificCredentialError()
