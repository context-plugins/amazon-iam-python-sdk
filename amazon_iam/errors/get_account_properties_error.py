from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAccountPropertiesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAccountPropertiesError:
    def map(self, status_code: int, content: bytes) -> GetAccountPropertiesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_account_properties_error_mapper: Final[ErrorMapper[GetAccountPropertiesErrorBody]] = _GetAccountPropertiesError()
