from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAccountPasswordPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAccountPasswordPolicyError:
    def map(self, status_code: int, content: bytes) -> UpdateAccountPasswordPolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_account_password_policy_error_mapper: Final[
    ErrorMapper[UpdateAccountPasswordPolicyErrorBody]
] = _UpdateAccountPasswordPolicyError()
