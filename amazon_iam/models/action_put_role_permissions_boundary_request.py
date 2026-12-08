from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionPutRolePermissionsBoundaryRequest(SdkBaseModel):
    action: Literal["PutRolePermissionsBoundary"] = Field(default="PutRolePermissionsBoundary", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name (friendly name, not ARN) of the IAM role for which you want to set the permissions boundary."""

    permissions_boundary: str = Field(alias="PermissionsBoundary")
    """The ARN of the managed policy that is used to set the permissions boundary for the role. A permissions boundary
    policy defines the maximum permissions that identity-based policies can grant to an entity, but does not grant
    permissions. Permissions boundaries do not define the maximum permissions that a resource-based policy can grant to
    an entity. To learn more, see Permissions boundaries for IAM entities in the IAM User Guide. For more information
    about policy types, see Policy types in the IAM User Guide."""


class ActionPutRolePermissionsBoundaryRequestDict(TypedDict):
    action: Literal["PutRolePermissionsBoundary"]
    version: Literal["2010-05-08"]
    role_name: str
    permissions_boundary: str
