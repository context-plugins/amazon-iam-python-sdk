from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SimulateCustomPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SimulateCustomPolicyError:
    def map(self, status_code: int, content: bytes) -> SimulateCustomPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


simulate_custom_policy_error_mapper: Final[ErrorMapper[SimulateCustomPolicyErrorBody]] = _SimulateCustomPolicyError()
