from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAccountAliasErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAccountAliasError:
    def map(self, status_code: int, content: bytes) -> DeleteAccountAliasErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_account_alias_error_mapper: Final[ErrorMapper[DeleteAccountAliasErrorBody]] = _DeleteAccountAliasError()
