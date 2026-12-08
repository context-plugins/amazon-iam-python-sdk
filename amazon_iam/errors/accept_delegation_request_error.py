from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AcceptDelegationRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AcceptDelegationRequestError:
    def map(self, status_code: int, content: bytes) -> AcceptDelegationRequestErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


accept_delegation_request_error_mapper: Final[
    ErrorMapper[AcceptDelegationRequestErrorBody]
] = _AcceptDelegationRequestError()
