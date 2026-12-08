from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListServiceSpecificCredentialsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListServiceSpecificCredentialsError:
    def map(self, status_code: int, content: bytes) -> ListServiceSpecificCredentialsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_service_specific_credentials_error_mapper: Final[
    ErrorMapper[ListServiceSpecificCredentialsErrorBody]
] = _ListServiceSpecificCredentialsError()
