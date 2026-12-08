from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRoleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRoleError:
    def map(self, status_code: int, content: bytes) -> UpdateRoleErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_role_error_mapper: Final[ErrorMapper[UpdateRoleErrorBody]] = _UpdateRoleError()
