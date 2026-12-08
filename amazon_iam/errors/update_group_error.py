from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateGroupError:
    def map(self, status_code: int, content: bytes) -> UpdateGroupErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_group_error_mapper: Final[ErrorMapper[UpdateGroupErrorBody]] = _UpdateGroupError()
