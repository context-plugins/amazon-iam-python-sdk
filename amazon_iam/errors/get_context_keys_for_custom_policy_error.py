from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetContextKeysForCustomPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetContextKeysForCustomPolicyError:
    def map(self, status_code: int, content: bytes) -> GetContextKeysForCustomPolicyErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_context_keys_for_custom_policy_error_mapper: Final[
    ErrorMapper[GetContextKeysForCustomPolicyErrorBody]
] = _GetContextKeysForCustomPolicyError()
