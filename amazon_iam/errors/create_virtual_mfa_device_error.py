from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateVirtualMfaDeviceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateVirtualMfaDeviceError:
    def map(self, status_code: int, content: bytes) -> CreateVirtualMfaDeviceErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_virtual_mfa_device_error_mapper: Final[
    ErrorMapper[CreateVirtualMfaDeviceErrorBody]
] = _CreateVirtualMfaDeviceError()
