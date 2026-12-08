from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListInstanceProfileTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListInstanceProfileTagsError:
    def map(self, status_code: int, content: bytes) -> ListInstanceProfileTagsErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_instance_profile_tags_error_mapper: Final[
    ErrorMapper[ListInstanceProfileTagsErrorBody]
] = _ListInstanceProfileTagsError()
