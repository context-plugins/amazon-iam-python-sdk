from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagUserErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagUserError:
    def map(self, status_code: int, content: bytes) -> UntagUserErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_user_error_mapper: Final[ErrorMapper[UntagUserErrorBody]] = _UntagUserError()
