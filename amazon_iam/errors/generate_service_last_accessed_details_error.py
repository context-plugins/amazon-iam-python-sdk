from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateServiceLastAccessedDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateServiceLastAccessedDetailsError:
    def map(self, status_code: int, content: bytes) -> GenerateServiceLastAccessedDetailsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_service_last_accessed_details_error_mapper: Final[
    ErrorMapper[GenerateServiceLastAccessedDetailsErrorBody]
] = _GenerateServiceLastAccessedDetailsError()
