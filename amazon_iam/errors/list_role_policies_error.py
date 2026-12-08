from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRolePoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRolePoliciesError:
    def map(self, status_code: int, content: bytes) -> ListRolePoliciesErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_role_policies_error_mapper: Final[ErrorMapper[ListRolePoliciesErrorBody]] = _ListRolePoliciesError()
