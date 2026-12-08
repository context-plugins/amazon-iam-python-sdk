from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateOrganizationsAccessReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateOrganizationsAccessReportError:
    def map(self, status_code: int, content: bytes) -> GenerateOrganizationsAccessReportErrorBody:
        match status_code:
            case 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_organizations_access_report_error_mapper: Final[
    ErrorMapper[GenerateOrganizationsAccessReportErrorBody]
] = _GenerateOrganizationsAccessReportError()
