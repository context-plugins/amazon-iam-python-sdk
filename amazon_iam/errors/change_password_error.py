from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ChangePasswordErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ChangePasswordError:
    def map(self, status_code: int, content: bytes) -> ChangePasswordErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


change_password_error_mapper: Final[ErrorMapper[ChangePasswordErrorBody]] = _ChangePasswordError()
