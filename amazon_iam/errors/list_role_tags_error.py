from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRoleTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRoleTagsError:
    def map(self, status_code: int, content: bytes) -> ListRoleTagsErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_role_tags_error_mapper: Final[ErrorMapper[ListRoleTagsErrorBody]] = _ListRoleTagsError()
