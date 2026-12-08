from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePolicyVersionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePolicyVersionError:
    def map(self, status_code: int, content: bytes) -> CreatePolicyVersionErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_policy_version_error_mapper: Final[ErrorMapper[CreatePolicyVersionErrorBody]] = _CreatePolicyVersionError()
