from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetFederationTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetFederationTokenError:
    def map(self, status_code: int, content: bytes) -> GetFederationTokenErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_federation_token_error_mapper: Final[ErrorMapper[GetFederationTokenErrorBody]] = _GetFederationTokenError()
