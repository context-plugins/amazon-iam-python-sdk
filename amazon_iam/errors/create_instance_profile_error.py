from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateInstanceProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateInstanceProfileError:
    def map(self, status_code: int, content: bytes) -> CreateInstanceProfileErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_instance_profile_error_mapper: Final[ErrorMapper[CreateInstanceProfileErrorBody]] = _CreateInstanceProfileError()
