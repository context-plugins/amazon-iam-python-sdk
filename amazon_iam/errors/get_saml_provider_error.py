from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSamlProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSamlProviderError:
    def map(self, status_code: int, content: bytes) -> GetSamlProviderErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_saml_provider_error_mapper: Final[ErrorMapper[GetSamlProviderErrorBody]] = _GetSamlProviderError()
