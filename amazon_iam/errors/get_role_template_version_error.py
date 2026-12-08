from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRoleTemplateVersionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRoleTemplateVersionError:
    def map(self, status_code: int, content: bytes) -> GetRoleTemplateVersionErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_role_template_version_error_mapper: Final[
    ErrorMapper[GetRoleTemplateVersionErrorBody]
] = _GetRoleTemplateVersionError()
