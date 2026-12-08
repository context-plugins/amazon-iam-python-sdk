from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSamlProvidersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSamlProvidersError:
    def map(self, status_code: int, content: bytes) -> ListSamlProvidersErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_saml_providers_error_mapper: Final[ErrorMapper[ListSamlProvidersErrorBody]] = _ListSamlProvidersError()
