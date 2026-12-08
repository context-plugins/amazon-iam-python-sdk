from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateServiceLinkedRoleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateServiceLinkedRoleError:
    def map(self, status_code: int, content: bytes) -> CreateServiceLinkedRoleErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_service_linked_role_error_mapper: Final[
    ErrorMapper[CreateServiceLinkedRoleErrorBody]
] = _CreateServiceLinkedRoleError()
