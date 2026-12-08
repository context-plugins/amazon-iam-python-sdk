from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSamlProviderTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSamlProviderTagsError:
    def map(self, status_code: int, content: bytes) -> ListSamlProviderTagsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_saml_provider_tags_error_mapper: Final[ErrorMapper[ListSamlProviderTagsErrorBody]] = _ListSamlProviderTagsError()
