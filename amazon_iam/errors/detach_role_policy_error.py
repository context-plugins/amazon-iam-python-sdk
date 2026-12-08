from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachRolePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachRolePolicyError:
    def map(self, status_code: int, content: bytes) -> DetachRolePolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_role_policy_error_mapper: Final[ErrorMapper[DetachRolePolicyErrorBody]] = _DetachRolePolicyError()
