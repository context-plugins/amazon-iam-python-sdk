from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListGroupsForUserErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListGroupsForUserError:
    def map(self, status_code: int, content: bytes) -> ListGroupsForUserErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_groups_for_user_error_mapper: Final[ErrorMapper[ListGroupsForUserErrorBody]] = _ListGroupsForUserError()
