from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssumeRoleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssumeRoleError:
    def map(self, status_code: int, content: bytes) -> AssumeRoleErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


assume_role_error_mapper: Final[ErrorMapper[AssumeRoleErrorBody]] = _AssumeRoleError()
