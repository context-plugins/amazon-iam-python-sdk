from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagRoleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagRoleError:
    def map(self, status_code: int, content: bytes) -> UntagRoleErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_role_error_mapper: Final[ErrorMapper[UntagRoleErrorBody]] = _UntagRoleError()
