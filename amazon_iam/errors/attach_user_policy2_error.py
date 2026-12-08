from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachUserPolicy2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachUserPolicy2Error:
    def map(self, status_code: int, content: bytes) -> AttachUserPolicy2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_user_policy2_error_mapper: Final[ErrorMapper[AttachUserPolicy2ErrorBody]] = _AttachUserPolicy2Error()
