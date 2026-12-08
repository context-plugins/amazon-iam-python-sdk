from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAttachedRolePoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAttachedRolePoliciesError:
    def map(self, status_code: int, content: bytes) -> ListAttachedRolePoliciesErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_attached_role_policies_error_mapper: Final[
    ErrorMapper[ListAttachedRolePoliciesErrorBody]
] = _ListAttachedRolePoliciesError()
