from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddClientIdToOpenIdConnectProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddClientIdToOpenIdConnectProviderError:
    def map(self, status_code: int, content: bytes) -> AddClientIdToOpenIdConnectProviderErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_client_id_to_open_id_connect_provider_error_mapper: Final[
    ErrorMapper[AddClientIdToOpenIdConnectProviderErrorBody]
] = _AddClientIdToOpenIdConnectProviderError()
