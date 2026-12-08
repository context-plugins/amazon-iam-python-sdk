from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSessionTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSessionTokenError:
    def map(self, status_code: int, content: bytes) -> GetSessionTokenErrorBody:
        match status_code:
            case 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_session_token_error_mapper: Final[ErrorMapper[GetSessionTokenErrorBody]] = _GetSessionTokenError()
