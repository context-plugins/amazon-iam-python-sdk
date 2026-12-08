from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetHumanReadableSummaryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetHumanReadableSummaryError:
    def map(self, status_code: int, content: bytes) -> GetHumanReadableSummaryErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_human_readable_summary_error_mapper: Final[
    ErrorMapper[GetHumanReadableSummaryErrorBody]
] = _GetHumanReadableSummaryError()
