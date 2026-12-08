from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRolePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRolePolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteRolePolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_role_policy_error_mapper: Final[ErrorMapper[DeleteRolePolicyErrorBody]] = _DeleteRolePolicyError()
