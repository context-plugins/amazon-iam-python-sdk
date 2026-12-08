from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetUserPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetUserPolicyError:
    def map(self, status_code: int, content: bytes) -> GetUserPolicyErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_user_policy_error_mapper: Final[ErrorMapper[GetUserPolicyErrorBody]] = _GetUserPolicyError()
