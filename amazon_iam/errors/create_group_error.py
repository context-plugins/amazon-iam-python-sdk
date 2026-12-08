from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateGroupError:
    def map(self, status_code: int, content: bytes) -> CreateGroupErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_group_error_mapper: Final[ErrorMapper[CreateGroupErrorBody]] = _CreateGroupError()
