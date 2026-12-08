from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DecodeAuthorizationMessageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DecodeAuthorizationMessageError:
    def map(self, status_code: int, content: bytes) -> DecodeAuthorizationMessageErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


decode_authorization_message_error_mapper: Final[
    ErrorMapper[DecodeAuthorizationMessageErrorBody]
] = _DecodeAuthorizationMessageError()
