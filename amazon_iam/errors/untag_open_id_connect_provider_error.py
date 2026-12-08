from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagOpenIdConnectProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagOpenIdConnectProviderError:
    def map(self, status_code: int, content: bytes) -> UntagOpenIdConnectProviderErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_open_id_connect_provider_error_mapper: Final[
    ErrorMapper[UntagOpenIdConnectProviderErrorBody]
] = _UntagOpenIdConnectProviderError()
