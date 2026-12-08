from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPoliciesGrantingServiceAccessErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPoliciesGrantingServiceAccessError:
    def map(self, status_code: int, content: bytes) -> ListPoliciesGrantingServiceAccessErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_policies_granting_service_access_error_mapper: Final[
    ErrorMapper[ListPoliciesGrantingServiceAccessErrorBody]
] = _ListPoliciesGrantingServiceAccessError()
