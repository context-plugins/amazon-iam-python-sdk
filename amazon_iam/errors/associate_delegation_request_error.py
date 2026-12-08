from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateDelegationRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateDelegationRequestError:
    def map(self, status_code: int, content: bytes) -> AssociateDelegationRequestErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_delegation_request_error_mapper: Final[
    ErrorMapper[AssociateDelegationRequestErrorBody]
] = _AssociateDelegationRequestError()
