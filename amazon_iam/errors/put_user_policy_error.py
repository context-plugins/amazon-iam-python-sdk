from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutUserPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutUserPolicyError:
    def map(self, status_code: int, content: bytes) -> PutUserPolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_user_policy_error_mapper: Final[ErrorMapper[PutUserPolicyErrorBody]] = _PutUserPolicyError()
