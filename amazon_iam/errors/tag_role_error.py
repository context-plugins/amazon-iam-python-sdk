from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TagRoleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TagRoleError:
    def map(self, status_code: int, content: bytes) -> TagRoleErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tag_role_error_mapper: Final[ErrorMapper[TagRoleErrorBody]] = _TagRoleError()
