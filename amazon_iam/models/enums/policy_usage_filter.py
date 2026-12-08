from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyUsageFilter(str, Enum):
    """The policy usage method to use for filtering the results. To list only permissions policies, set
    PolicyUsageFilter to PermissionsPolicy. To list only the policies used to set permissions boundaries, set the value
    to PermissionsBoundary. This parameter is optional. If it is not included, all policies are returned."""

    PERMISSIONS_POLICY = "PermissionsPolicy"
    PERMISSIONS_BOUNDARY = "PermissionsBoundary"

    __str__ = str.__str__


PolicyUsageFilterOrStr: TypeAlias = Annotated[PolicyUsageFilter | str, open_enum_validator(PolicyUsageFilter)]
