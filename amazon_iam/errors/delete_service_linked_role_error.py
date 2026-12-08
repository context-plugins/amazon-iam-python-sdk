from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteServiceLinkedRoleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteServiceLinkedRoleError:
    def map(self, status_code: int, content: bytes) -> DeleteServiceLinkedRoleErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_service_linked_role_error_mapper: Final[
    ErrorMapper[DeleteServiceLinkedRoleErrorBody]
] = _DeleteServiceLinkedRoleError()
