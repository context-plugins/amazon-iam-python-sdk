from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddUserToGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddUserToGroupError:
    def map(self, status_code: int, content: bytes) -> AddUserToGroupErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_user_to_group_error_mapper: Final[ErrorMapper[AddUserToGroupErrorBody]] = _AddUserToGroupError()
