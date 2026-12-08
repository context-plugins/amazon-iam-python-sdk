from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutAccountPropertiesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutAccountPropertiesError:
    def map(self, status_code: int, content: bytes) -> PutAccountPropertiesErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_account_properties_error_mapper: Final[ErrorMapper[PutAccountPropertiesErrorBody]] = _PutAccountPropertiesError()
