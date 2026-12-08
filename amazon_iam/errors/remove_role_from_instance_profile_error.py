from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveRoleFromInstanceProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveRoleFromInstanceProfileError:
    def map(self, status_code: int, content: bytes) -> RemoveRoleFromInstanceProfileErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_role_from_instance_profile_error_mapper: Final[
    ErrorMapper[RemoveRoleFromInstanceProfileErrorBody]
] = _RemoveRoleFromInstanceProfileError()
