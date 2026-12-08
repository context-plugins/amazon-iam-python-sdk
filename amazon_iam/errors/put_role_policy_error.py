from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRolePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRolePolicyError:
    def map(self, status_code: int, content: bytes) -> PutRolePolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_role_policy_error_mapper: Final[ErrorMapper[PutRolePolicyErrorBody]] = _PutRolePolicyError()
