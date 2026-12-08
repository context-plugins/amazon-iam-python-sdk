from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOpenIdConnectProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOpenIdConnectProviderError:
    def map(self, status_code: int, content: bytes) -> GetOpenIdConnectProviderErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_open_id_connect_provider_error_mapper: Final[
    ErrorMapper[GetOpenIdConnectProviderErrorBody]
] = _GetOpenIdConnectProviderError()
