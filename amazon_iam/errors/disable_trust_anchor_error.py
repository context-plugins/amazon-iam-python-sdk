from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_unavailable_exception import ServiceUnavailableException

DisableTrustAnchorErrorBody: TypeAlias = (
    AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError
)


@dataclass(frozen=True, slots=True)
class _DisableTrustAnchorError:
    def map(self, status_code: int, content: bytes) -> DisableTrustAnchorErrorBody:
        match status_code:
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


disable_trust_anchor_error_mapper: Final[ErrorMapper[DisableTrustAnchorErrorBody]] = _DisableTrustAnchorError()
