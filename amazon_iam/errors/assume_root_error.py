from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssumeRootErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssumeRootError:
    def map(self, status_code: int, content: bytes) -> AssumeRootErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


assume_root_error_mapper: Final[ErrorMapper[AssumeRootErrorBody]] = _AssumeRootError()
