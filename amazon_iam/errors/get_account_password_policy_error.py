from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAccountPasswordPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAccountPasswordPolicyError:
    def map(self, status_code: int, content: bytes) -> GetAccountPasswordPolicyErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_account_password_policy_error_mapper: Final[
    ErrorMapper[GetAccountPasswordPolicyErrorBody]
] = _GetAccountPasswordPolicyError()
