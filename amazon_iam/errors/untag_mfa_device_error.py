from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagMfaDeviceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagMfaDeviceError:
    def map(self, status_code: int, content: bytes) -> UntagMfaDeviceErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_mfa_device_error_mapper: Final[ErrorMapper[UntagMfaDeviceErrorBody]] = _UntagMfaDeviceError()
