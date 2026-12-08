from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLoginProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLoginProfileError:
    def map(self, status_code: int, content: bytes) -> DeleteLoginProfileErrorBody:
        match status_code:
            case 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_login_profile_error_mapper: Final[ErrorMapper[DeleteLoginProfileErrorBody]] = _DeleteLoginProfileError()
