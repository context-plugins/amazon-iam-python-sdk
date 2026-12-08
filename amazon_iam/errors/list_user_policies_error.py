from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListUserPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListUserPoliciesError:
    def map(self, status_code: int, content: bytes) -> ListUserPoliciesErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_user_policies_error_mapper: Final[ErrorMapper[ListUserPoliciesErrorBody]] = _ListUserPoliciesError()
