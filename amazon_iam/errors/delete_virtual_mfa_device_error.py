from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteVirtualMfaDeviceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteVirtualMfaDeviceError:
    def map(self, status_code: int, content: bytes) -> DeleteVirtualMfaDeviceErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_virtual_mfa_device_error_mapper: Final[
    ErrorMapper[DeleteVirtualMfaDeviceErrorBody]
] = _DeleteVirtualMfaDeviceError()
