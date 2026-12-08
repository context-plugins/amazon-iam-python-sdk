from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveClientIdFromOpenIdConnectProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveClientIdFromOpenIdConnectProviderError:
    def map(self, status_code: int, content: bytes) -> RemoveClientIdFromOpenIdConnectProviderErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_client_id_from_open_id_connect_provider_error_mapper: Final[
    ErrorMapper[RemoveClientIdFromOpenIdConnectProviderErrorBody]
] = _RemoveClientIdFromOpenIdConnectProviderError()
