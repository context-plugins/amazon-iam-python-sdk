from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetGroupPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetGroupPolicyError:
    def map(self, status_code: int, content: bytes) -> GetGroupPolicyErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_group_policy_error_mapper: Final[ErrorMapper[GetGroupPolicyErrorBody]] = _GetGroupPolicyError()
