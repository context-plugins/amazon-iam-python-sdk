from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetServiceLastAccessedDetailsWithEntitiesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetServiceLastAccessedDetailsWithEntitiesError:
    def map(self, status_code: int, content: bytes) -> GetServiceLastAccessedDetailsWithEntitiesErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_service_last_accessed_details_with_entities_error_mapper: Final[
    ErrorMapper[GetServiceLastAccessedDetailsWithEntitiesErrorBody]
] = _GetServiceLastAccessedDetailsWithEntitiesError()
