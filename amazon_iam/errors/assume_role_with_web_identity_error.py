from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssumeRoleWithWebIdentityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssumeRoleWithWebIdentityError:
    def map(self, status_code: int, content: bytes) -> AssumeRoleWithWebIdentityErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


assume_role_with_web_identity_error_mapper: Final[
    ErrorMapper[AssumeRoleWithWebIdentityErrorBody]
] = _AssumeRoleWithWebIdentityError()
