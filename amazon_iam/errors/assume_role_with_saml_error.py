from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssumeRoleWithSamlErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssumeRoleWithSamlError:
    def map(self, status_code: int, content: bytes) -> AssumeRoleWithSamlErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


assume_role_with_saml_error_mapper: Final[ErrorMapper[AssumeRoleWithSamlErrorBody]] = _AssumeRoleWithSamlError()
