from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAccountSummaryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAccountSummaryError:
    def map(self, status_code: int, content: bytes) -> GetAccountSummaryErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_account_summary_error_mapper: Final[ErrorMapper[GetAccountSummaryErrorBody]] = _GetAccountSummaryError()
