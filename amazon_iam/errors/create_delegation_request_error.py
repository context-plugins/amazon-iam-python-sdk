from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDelegationRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDelegationRequestError:
    def map(self, status_code: int, content: bytes) -> CreateDelegationRequestErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_delegation_request_error_mapper: Final[
    ErrorMapper[CreateDelegationRequestErrorBody]
] = _CreateDelegationRequestError()
