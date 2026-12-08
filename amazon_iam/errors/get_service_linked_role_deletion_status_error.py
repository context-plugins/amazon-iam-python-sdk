from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetServiceLinkedRoleDeletionStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetServiceLinkedRoleDeletionStatusError:
    def map(self, status_code: int, content: bytes) -> GetServiceLinkedRoleDeletionStatusErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_service_linked_role_deletion_status_error_mapper: Final[
    ErrorMapper[GetServiceLinkedRoleDeletionStatusErrorBody]
] = _GetServiceLinkedRoleDeletionStatusError()
