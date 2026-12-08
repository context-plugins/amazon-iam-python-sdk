from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RejectDelegationRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RejectDelegationRequestError:
    def map(self, status_code: int, content: bytes) -> RejectDelegationRequestErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reject_delegation_request_error_mapper: Final[
    ErrorMapper[RejectDelegationRequestErrorBody]
] = _RejectDelegationRequestError()
