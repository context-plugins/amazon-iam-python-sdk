from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveUserFromGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveUserFromGroupError:
    def map(self, status_code: int, content: bytes) -> RemoveUserFromGroupErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_user_from_group_error_mapper: Final[ErrorMapper[RemoveUserFromGroupErrorBody]] = _RemoveUserFromGroupError()
