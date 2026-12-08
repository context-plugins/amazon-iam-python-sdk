from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListGroupPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListGroupPoliciesError:
    def map(self, status_code: int, content: bytes) -> ListGroupPoliciesErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_group_policies_error_mapper: Final[ErrorMapper[ListGroupPoliciesErrorBody]] = _ListGroupPoliciesError()
