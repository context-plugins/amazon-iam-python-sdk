from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteUserPermissionsBoundaryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteUserPermissionsBoundaryError:
    def map(self, status_code: int, content: bytes) -> DeleteUserPermissionsBoundaryErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_user_permissions_boundary_error_mapper: Final[
    ErrorMapper[DeleteUserPermissionsBoundaryErrorBody]
] = _DeleteUserPermissionsBoundaryError()
