from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagInstanceProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagInstanceProfileError:
    def map(self, status_code: int, content: bytes) -> UntagInstanceProfileErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_instance_profile_error_mapper: Final[ErrorMapper[UntagInstanceProfileErrorBody]] = _UntagInstanceProfileError()
