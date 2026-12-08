from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachUserPolicy2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachUserPolicy2Error:
    def map(self, status_code: int, content: bytes) -> DetachUserPolicy2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_user_policy2_error_mapper: Final[ErrorMapper[DetachUserPolicy2ErrorBody]] = _DetachUserPolicy2Error()
