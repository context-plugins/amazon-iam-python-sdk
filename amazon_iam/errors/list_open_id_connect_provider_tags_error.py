from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListOpenIdConnectProviderTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListOpenIdConnectProviderTagsError:
    def map(self, status_code: int, content: bytes) -> ListOpenIdConnectProviderTagsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_open_id_connect_provider_tags_error_mapper: Final[
    ErrorMapper[ListOpenIdConnectProviderTagsErrorBody]
] = _ListOpenIdConnectProviderTagsError()
