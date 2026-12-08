from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveUserFromGroup2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveUserFromGroup2Error:
    def map(self, status_code: int, content: bytes) -> RemoveUserFromGroup2ErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_user_from_group2_error_mapper: Final[ErrorMapper[RemoveUserFromGroup2ErrorBody]] = _RemoveUserFromGroup2Error()
