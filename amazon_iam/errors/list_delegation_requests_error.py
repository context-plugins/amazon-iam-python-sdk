from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDelegationRequestsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDelegationRequestsError:
    def map(self, status_code: int, content: bytes) -> ListDelegationRequestsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_delegation_requests_error_mapper: Final[
    ErrorMapper[ListDelegationRequestsErrorBody]
] = _ListDelegationRequestsError()
