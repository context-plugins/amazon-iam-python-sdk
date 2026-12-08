from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableOutboundWebIdentityFederationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableOutboundWebIdentityFederationError:
    def map(self, status_code: int, content: bytes) -> EnableOutboundWebIdentityFederationErrorBody:
        match status_code:
            case 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_outbound_web_identity_federation_error_mapper: Final[
    ErrorMapper[EnableOutboundWebIdentityFederationErrorBody]
] = _EnableOutboundWebIdentityFederationError()
