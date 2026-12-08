from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetInstanceProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetInstanceProfileError:
    def map(self, status_code: int, content: bytes) -> GetInstanceProfileErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_instance_profile_error_mapper: Final[ErrorMapper[GetInstanceProfileErrorBody]] = _GetInstanceProfileError()
