from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSshPublicKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSshPublicKeyError:
    def map(self, status_code: int, content: bytes) -> GetSshPublicKeyErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_ssh_public_key_error_mapper: Final[ErrorMapper[GetSshPublicKeyErrorBody]] = _GetSshPublicKeyError()
