from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDelegationRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDelegationRequestError:
    def map(self, status_code: int, content: bytes) -> UpdateDelegationRequestErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_delegation_request_error_mapper: Final[
    ErrorMapper[UpdateDelegationRequestErrorBody]
] = _UpdateDelegationRequestError()
