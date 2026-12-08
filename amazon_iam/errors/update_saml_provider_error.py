from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateSamlProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateSamlProviderError:
    def map(self, status_code: int, content: bytes) -> UpdateSamlProviderErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_saml_provider_error_mapper: Final[ErrorMapper[UpdateSamlProviderErrorBody]] = _UpdateSamlProviderError()
