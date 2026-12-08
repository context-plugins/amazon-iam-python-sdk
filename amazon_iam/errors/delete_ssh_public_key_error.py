from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSshPublicKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSshPublicKeyError:
    def map(self, status_code: int, content: bytes) -> DeleteSshPublicKeyErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_ssh_public_key_error_mapper: Final[ErrorMapper[DeleteSshPublicKeyErrorBody]] = _DeleteSshPublicKeyError()
