from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListOpenIdConnectProvidersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListOpenIdConnectProvidersError:
    def map(self, status_code: int, content: bytes) -> ListOpenIdConnectProvidersErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_open_id_connect_providers_error_mapper: Final[
    ErrorMapper[ListOpenIdConnectProvidersErrorBody]
] = _ListOpenIdConnectProvidersError()
