from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAccessKeysErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAccessKeysError:
    def map(self, status_code: int, content: bytes) -> ListAccessKeysErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_access_keys_error_mapper: Final[ErrorMapper[ListAccessKeysErrorBody]] = _ListAccessKeysError()
