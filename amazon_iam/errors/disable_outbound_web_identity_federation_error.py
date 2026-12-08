from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableOutboundWebIdentityFederationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableOutboundWebIdentityFederationError:
    def map(self, status_code: int, content: bytes) -> DisableOutboundWebIdentityFederationErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_outbound_web_identity_federation_error_mapper: Final[
    ErrorMapper[DisableOutboundWebIdentityFederationErrorBody]
] = _DisableOutboundWebIdentityFederationError()
