from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateOpenIdConnectProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateOpenIdConnectProviderError:
    def map(self, status_code: int, content: bytes) -> CreateOpenIdConnectProviderErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_open_id_connect_provider_error_mapper: Final[
    ErrorMapper[CreateOpenIdConnectProviderErrorBody]
] = _CreateOpenIdConnectProviderError()
