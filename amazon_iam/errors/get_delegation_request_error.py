from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDelegationRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDelegationRequestError:
    def map(self, status_code: int, content: bytes) -> GetDelegationRequestErrorBody:
        match status_code:
            case 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_delegation_request_error_mapper: Final[ErrorMapper[GetDelegationRequestErrorBody]] = _GetDelegationRequestError()
