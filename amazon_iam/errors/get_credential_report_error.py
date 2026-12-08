from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCredentialReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCredentialReportError:
    def map(self, status_code: int, content: bytes) -> GetCredentialReportErrorBody:
        match status_code:
            case 404 | 410 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_credential_report_error_mapper: Final[ErrorMapper[GetCredentialReportErrorBody]] = _GetCredentialReportError()
