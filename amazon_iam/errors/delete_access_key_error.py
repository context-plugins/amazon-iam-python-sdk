from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAccessKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAccessKeyError:
    def map(self, status_code: int, content: bytes) -> DeleteAccessKeyErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_access_key_error_mapper: Final[ErrorMapper[DeleteAccessKeyErrorBody]] = _DeleteAccessKeyError()
