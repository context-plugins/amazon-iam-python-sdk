from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListUserTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListUserTagsError:
    def map(self, status_code: int, content: bytes) -> ListUserTagsErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_user_tags_error_mapper: Final[ErrorMapper[ListUserTagsErrorBody]] = _ListUserTagsError()
