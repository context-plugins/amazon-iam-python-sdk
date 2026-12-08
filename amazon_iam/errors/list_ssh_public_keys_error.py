from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSshPublicKeysErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSshPublicKeysError:
    def map(self, status_code: int, content: bytes) -> ListSshPublicKeysErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_ssh_public_keys_error_mapper: Final[ErrorMapper[ListSshPublicKeysErrorBody]] = _ListSshPublicKeysError()
