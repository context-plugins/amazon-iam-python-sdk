from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UploadSshPublicKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UploadSshPublicKeyError:
    def map(self, status_code: int, content: bytes) -> UploadSshPublicKeyErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


upload_ssh_public_key_error_mapper: Final[ErrorMapper[UploadSshPublicKeyErrorBody]] = _UploadSshPublicKeyError()
