from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListInstanceProfilesForRoleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListInstanceProfilesForRoleError:
    def map(self, status_code: int, content: bytes) -> ListInstanceProfilesForRoleErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_instance_profiles_for_role_error_mapper: Final[
    ErrorMapper[ListInstanceProfilesForRoleErrorBody]
] = _ListInstanceProfilesForRoleError()
