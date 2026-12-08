from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddRoleToInstanceProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddRoleToInstanceProfileError:
    def map(self, status_code: int, content: bytes) -> AddRoleToInstanceProfileErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_role_to_instance_profile_error_mapper: Final[
    ErrorMapper[AddRoleToInstanceProfileErrorBody]
] = _AddRoleToInstanceProfileError()
