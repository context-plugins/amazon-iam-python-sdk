from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOrganizationsAccessReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOrganizationsAccessReportError:
    def map(self, status_code: int, content: bytes) -> GetOrganizationsAccessReportErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_organizations_access_report_error_mapper: Final[
    ErrorMapper[GetOrganizationsAccessReportErrorBody]
] = _GetOrganizationsAccessReportError()
