from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListInstanceProfilesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListInstanceProfilesError:
    def map(self, status_code: int, content: bytes) -> ListInstanceProfilesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_instance_profiles_error_mapper: Final[ErrorMapper[ListInstanceProfilesErrorBody]] = _ListInstanceProfilesError()
