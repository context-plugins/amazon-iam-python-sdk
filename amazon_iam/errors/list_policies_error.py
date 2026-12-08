from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPoliciesError:
    def map(self, status_code: int, content: bytes) -> ListPoliciesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_policies_error_mapper: Final[ErrorMapper[ListPoliciesErrorBody]] = _ListPoliciesError()
