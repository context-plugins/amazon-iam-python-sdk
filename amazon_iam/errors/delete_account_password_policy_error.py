from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAccountPasswordPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAccountPasswordPolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteAccountPasswordPolicyErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_account_password_policy_error_mapper: Final[
    ErrorMapper[DeleteAccountPasswordPolicyErrorBody]
] = _DeleteAccountPasswordPolicyError()
