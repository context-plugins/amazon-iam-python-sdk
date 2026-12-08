from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TagUserErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TagUserError:
    def map(self, status_code: int, content: bytes) -> TagUserErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tag_user_error_mapper: Final[ErrorMapper[TagUserErrorBody]] = _TagUserError()
