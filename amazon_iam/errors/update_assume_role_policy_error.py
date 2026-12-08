from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAssumeRolePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAssumeRolePolicyError:
    def map(self, status_code: int, content: bytes) -> UpdateAssumeRolePolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_assume_role_policy_error_mapper: Final[
    ErrorMapper[UpdateAssumeRolePolicyErrorBody]
] = _UpdateAssumeRolePolicyError()
