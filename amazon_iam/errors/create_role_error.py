from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateRoleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateRoleError:
    def map(self, status_code: int, content: bytes) -> CreateRoleErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_role_error_mapper: Final[ErrorMapper[CreateRoleErrorBody]] = _CreateRoleError()
