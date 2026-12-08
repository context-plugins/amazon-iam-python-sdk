from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableMfaDeviceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableMfaDeviceError:
    def map(self, status_code: int, content: bytes) -> EnableMfaDeviceErrorBody:
        match status_code:
            case 403 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_mfa_device_error_mapper: Final[ErrorMapper[EnableMfaDeviceErrorBody]] = _EnableMfaDeviceError()
