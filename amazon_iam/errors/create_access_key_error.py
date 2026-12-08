from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAccessKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAccessKeyError:
    def map(self, status_code: int, content: bytes) -> CreateAccessKeyErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_access_key_error_mapper: Final[ErrorMapper[CreateAccessKeyErrorBody]] = _CreateAccessKeyError()
