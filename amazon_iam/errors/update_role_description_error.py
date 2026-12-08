from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRoleDescriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRoleDescriptionError:
    def map(self, status_code: int, content: bytes) -> UpdateRoleDescriptionErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_role_description_error_mapper: Final[ErrorMapper[UpdateRoleDescriptionErrorBody]] = _UpdateRoleDescriptionError()
