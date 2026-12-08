from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetWebIdentityTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetWebIdentityTokenError:
    def map(self, status_code: int, content: bytes) -> GetWebIdentityTokenErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_web_identity_token_error_mapper: Final[ErrorMapper[GetWebIdentityTokenErrorBody]] = _GetWebIdentityTokenError()
