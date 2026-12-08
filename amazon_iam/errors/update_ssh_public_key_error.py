from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateSshPublicKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateSshPublicKeyError:
    def map(self, status_code: int, content: bytes) -> UpdateSshPublicKeyErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_ssh_public_key_error_mapper: Final[ErrorMapper[UpdateSshPublicKeyErrorBody]] = _UpdateSshPublicKeyError()
