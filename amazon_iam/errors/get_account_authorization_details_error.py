from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAccountAuthorizationDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAccountAuthorizationDetailsError:
    def map(self, status_code: int, content: bytes) -> GetAccountAuthorizationDetailsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_account_authorization_details_error_mapper: Final[
    ErrorMapper[GetAccountAuthorizationDetailsErrorBody]
] = _GetAccountAuthorizationDetailsError()
