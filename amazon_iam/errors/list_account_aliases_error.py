from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAccountAliasesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAccountAliasesError:
    def map(self, status_code: int, content: bytes) -> ListAccountAliasesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_account_aliases_error_mapper: Final[ErrorMapper[ListAccountAliasesErrorBody]] = _ListAccountAliasesError()
