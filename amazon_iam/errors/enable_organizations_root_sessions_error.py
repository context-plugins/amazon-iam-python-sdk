from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableOrganizationsRootSessionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableOrganizationsRootSessionsError:
    def map(self, status_code: int, content: bytes) -> EnableOrganizationsRootSessionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_organizations_root_sessions_error_mapper: Final[
    ErrorMapper[EnableOrganizationsRootSessionsErrorBody]
] = _EnableOrganizationsRootSessionsError()
