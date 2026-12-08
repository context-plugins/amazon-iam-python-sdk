from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAccountAliasErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAccountAliasError:
    def map(self, status_code: int, content: bytes) -> CreateAccountAliasErrorBody:
        match status_code:
            case 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_account_alias_error_mapper: Final[ErrorMapper[CreateAccountAliasErrorBody]] = _CreateAccountAliasError()
