from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateOpenIdConnectProviderThumbprintErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateOpenIdConnectProviderThumbprintError:
    def map(self, status_code: int, content: bytes) -> UpdateOpenIdConnectProviderThumbprintErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_open_id_connect_provider_thumbprint_error_mapper: Final[
    ErrorMapper[UpdateOpenIdConnectProviderThumbprintErrorBody]
] = _UpdateOpenIdConnectProviderThumbprintError()
