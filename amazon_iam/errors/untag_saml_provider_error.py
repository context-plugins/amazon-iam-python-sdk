from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagSamlProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagSamlProviderError:
    def map(self, status_code: int, content: bytes) -> UntagSamlProviderErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_saml_provider_error_mapper: Final[ErrorMapper[UntagSamlProviderErrorBody]] = _UntagSamlProviderError()
