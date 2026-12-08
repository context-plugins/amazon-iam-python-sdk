from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteOpenIdConnectProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteOpenIdConnectProviderError:
    def map(self, status_code: int, content: bytes) -> DeleteOpenIdConnectProviderErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_open_id_connect_provider_error_mapper: Final[
    ErrorMapper[DeleteOpenIdConnectProviderErrorBody]
] = _DeleteOpenIdConnectProviderError()
