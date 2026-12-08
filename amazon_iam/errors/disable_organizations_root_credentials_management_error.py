from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableOrganizationsRootCredentialsManagementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableOrganizationsRootCredentialsManagementError:
    def map(self, status_code: int, content: bytes) -> DisableOrganizationsRootCredentialsManagementErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_organizations_root_credentials_management_error_mapper: Final[
    ErrorMapper[DisableOrganizationsRootCredentialsManagementErrorBody]
] = _DisableOrganizationsRootCredentialsManagementError()
