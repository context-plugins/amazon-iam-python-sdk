from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListMfaDevicesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListMfaDevicesError:
    def map(self, status_code: int, content: bytes) -> ListMfaDevicesErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_mfa_devices_error_mapper: Final[ErrorMapper[ListMfaDevicesErrorBody]] = _ListMfaDevicesError()
