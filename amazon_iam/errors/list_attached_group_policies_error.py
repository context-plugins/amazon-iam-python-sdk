from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAttachedGroupPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAttachedGroupPoliciesError:
    def map(self, status_code: int, content: bytes) -> ListAttachedGroupPoliciesErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_attached_group_policies_error_mapper: Final[
    ErrorMapper[ListAttachedGroupPoliciesErrorBody]
] = _ListAttachedGroupPoliciesError()
