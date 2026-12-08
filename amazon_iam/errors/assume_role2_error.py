from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssumeRole2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssumeRole2Error:
    def map(self, status_code: int, content: bytes) -> AssumeRole2ErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


assume_role2_error_mapper: Final[ErrorMapper[AssumeRole2ErrorBody]] = _AssumeRole2Error()
