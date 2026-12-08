from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteRolePermissionsBoundaryRequest(SdkBaseModel):
    action: Literal["DeleteRolePermissionsBoundary"] = Field(default="DeleteRolePermissionsBoundary", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name (friendly name, not ARN) of the IAM role from which you want to remove the permissions boundary."""


class ActionDeleteRolePermissionsBoundaryRequestDict(TypedDict):
    action: Literal["DeleteRolePermissionsBoundary"]
    version: Literal["2010-05-08"]
    role_name: str
