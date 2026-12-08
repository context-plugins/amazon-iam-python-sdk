from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListMfaDeviceTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListMfaDeviceTagsError:
    def map(self, status_code: int, content: bytes) -> ListMfaDeviceTagsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_mfa_device_tags_error_mapper: Final[ErrorMapper[ListMfaDeviceTagsErrorBody]] = _ListMfaDeviceTagsError()
