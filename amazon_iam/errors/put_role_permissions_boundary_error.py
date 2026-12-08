from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRolePermissionsBoundaryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRolePermissionsBoundaryError:
    def map(self, status_code: int, content: bytes) -> PutRolePermissionsBoundaryErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_role_permissions_boundary_error_mapper: Final[
    ErrorMapper[PutRolePermissionsBoundaryErrorBody]
] = _PutRolePermissionsBoundaryError()
