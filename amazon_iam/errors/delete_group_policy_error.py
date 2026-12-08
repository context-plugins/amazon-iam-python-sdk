from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteGroupPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteGroupPolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteGroupPolicyErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_group_policy_error_mapper: Final[ErrorMapper[DeleteGroupPolicyErrorBody]] = _DeleteGroupPolicyError()
