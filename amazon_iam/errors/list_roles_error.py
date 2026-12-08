from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRolesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRolesError:
    def map(self, status_code: int, content: bytes) -> ListRolesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_roles_error_mapper: Final[ErrorMapper[ListRolesErrorBody]] = _ListRolesError()
