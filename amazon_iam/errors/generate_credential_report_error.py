from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateCredentialReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateCredentialReportError:
    def map(self, status_code: int, content: bytes) -> GenerateCredentialReportErrorBody:
        match status_code:
            case 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_credential_report_error_mapper: Final[
    ErrorMapper[GenerateCredentialReportErrorBody]
] = _GenerateCredentialReportError()
