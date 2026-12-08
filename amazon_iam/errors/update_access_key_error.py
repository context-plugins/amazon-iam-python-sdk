from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAccessKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAccessKeyError:
    def map(self, status_code: int, content: bytes) -> UpdateAccessKeyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_access_key_error_mapper: Final[ErrorMapper[UpdateAccessKeyErrorBody]] = _UpdateAccessKeyError()
