from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOutboundWebIdentityFederationInfoErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOutboundWebIdentityFederationInfoError:
    def map(self, status_code: int, content: bytes) -> GetOutboundWebIdentityFederationInfoErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_outbound_web_identity_federation_info_error_mapper: Final[
    ErrorMapper[GetOutboundWebIdentityFederationInfoErrorBody]
] = _GetOutboundWebIdentityFederationInfoError()
