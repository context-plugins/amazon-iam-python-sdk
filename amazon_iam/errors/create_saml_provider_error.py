from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateSamlProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateSamlProviderError:
    def map(self, status_code: int, content: bytes) -> CreateSamlProviderErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_saml_provider_error_mapper: Final[ErrorMapper[CreateSamlProviderErrorBody]] = _CreateSamlProviderError()
