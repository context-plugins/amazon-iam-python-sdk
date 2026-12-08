from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteUserPermissionsBoundaryRequest(SdkBaseModel):
    action: Literal["DeleteUserPermissionsBoundary"] = Field(default="DeleteUserPermissionsBoundary", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name (friendly name, not ARN) of the IAM user from which you want to remove the permissions boundary."""


class ActionDeleteUserPermissionsBoundaryRequestDict(TypedDict):
    action: Literal["DeleteUserPermissionsBoundary"]
    version: Literal["2010-05-08"]
    user_name: str
