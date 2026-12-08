from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableOrganizationsRootSessionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableOrganizationsRootSessionsError:
    def map(self, status_code: int, content: bytes) -> DisableOrganizationsRootSessionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_organizations_root_sessions_error_mapper: Final[
    ErrorMapper[DisableOrganizationsRootSessionsErrorBody]
] = _DisableOrganizationsRootSessionsError()
