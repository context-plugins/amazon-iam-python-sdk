from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException

GetCrlErrorBody: TypeAlias = ResourceNotFoundException | ServiceUnavailableException | RawError


@dataclass(frozen=True, slots=True)
class _GetCrlError:
    def map(self, status_code: int, content: bytes) -> GetCrlErrorBody:
        match status_code:
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


get_crl_error_mapper: Final[ErrorMapper[GetCrlErrorBody]] = _GetCrlError()
