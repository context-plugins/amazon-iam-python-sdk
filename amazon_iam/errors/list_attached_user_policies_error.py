from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAttachedUserPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAttachedUserPoliciesError:
    def map(self, status_code: int, content: bytes) -> ListAttachedUserPoliciesErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_attached_user_policies_error_mapper: Final[
    ErrorMapper[ListAttachedUserPoliciesErrorBody]
] = _ListAttachedUserPoliciesError()
