from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.validation_exception import ValidationException

ListProfiles2ErrorBody: TypeAlias = ValidationException | AccessDeniedException | ServiceUnavailableException | RawError


@dataclass(frozen=True, slots=True)
class _ListProfiles2Error:
    def map(self, status_code: int, content: bytes) -> ListProfiles2ErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


list_profiles2_error_mapper: Final[ErrorMapper[ListProfiles2ErrorBody]] = _ListProfiles2Error()
