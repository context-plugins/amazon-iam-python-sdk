from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachRolePolicy2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachRolePolicy2Error:
    def map(self, status_code: int, content: bytes) -> DetachRolePolicy2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_role_policy2_error_mapper: Final[ErrorMapper[DetachRolePolicy2ErrorBody]] = _DetachRolePolicy2Error()
