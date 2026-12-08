from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPolicyTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPolicyTagsError:
    def map(self, status_code: int, content: bytes) -> ListPolicyTagsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_policy_tags_error_mapper: Final[ErrorMapper[ListPolicyTagsErrorBody]] = _ListPolicyTagsError()
