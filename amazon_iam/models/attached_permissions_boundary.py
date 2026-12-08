from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permissions_boundary_type import PermissionsBoundaryTypeOrStr


class AttachedPermissionsBoundary(SdkBaseModel):
    permissions_boundary_type: Optional[PermissionsBoundaryTypeOrStr] = Field(
        default=UNSET, alias="PermissionsBoundaryType"
    )
    """The permissions boundary usage type that indicates what type of IAM resource is used as the permissions boundary
    for an entity. This data type can only have a value of Policy."""

    permissions_boundary_arn: Optional[str] = Field(default=UNSET, alias="PermissionsBoundaryArn")
    """The ARN of the policy used to set the permissions boundary for the user or role."""


class AttachedPermissionsBoundaryDict(TypedDict):
    permissions_boundary_type: NotRequired[PermissionsBoundaryTypeOrStr]
    permissions_boundary_arn: NotRequired[str]
