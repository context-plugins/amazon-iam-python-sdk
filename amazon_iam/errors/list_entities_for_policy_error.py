from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEntitiesForPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEntitiesForPolicyError:
    def map(self, status_code: int, content: bytes) -> ListEntitiesForPolicyErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_entities_for_policy_error_mapper: Final[
    ErrorMapper[ListEntitiesForPolicyErrorBody]
] = _ListEntitiesForPolicyError()
