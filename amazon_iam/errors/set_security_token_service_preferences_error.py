from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetSecurityTokenServicePreferencesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetSecurityTokenServicePreferencesError:
    def map(self, status_code: int, content: bytes) -> SetSecurityTokenServicePreferencesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_security_token_service_preferences_error_mapper: Final[
    ErrorMapper[SetSecurityTokenServicePreferencesErrorBody]
] = _SetSecurityTokenServicePreferencesError()
