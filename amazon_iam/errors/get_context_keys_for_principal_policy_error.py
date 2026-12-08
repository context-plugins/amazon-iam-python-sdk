from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetContextKeysForPrincipalPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetContextKeysForPrincipalPolicyError:
    def map(self, status_code: int, content: bytes) -> GetContextKeysForPrincipalPolicyErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_context_keys_for_principal_policy_error_mapper: Final[
    ErrorMapper[GetContextKeysForPrincipalPolicyErrorBody]
] = _GetContextKeysForPrincipalPolicyError()
