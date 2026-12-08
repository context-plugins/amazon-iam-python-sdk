from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionsBoundaryType(str, Enum):
    """The permissions boundary usage type that indicates what type of IAM resource is used as the permissions boundary
    for an entity. This data type can only have a value of Policy."""

    PERMISSIONS_BOUNDARY_POLICY = "PermissionsBoundaryPolicy"

    __str__ = str.__str__


PermissionsBoundaryTypeOrStr: TypeAlias = Annotated[
    PermissionsBoundaryType | str, open_enum_validator(PermissionsBoundaryType)
]
