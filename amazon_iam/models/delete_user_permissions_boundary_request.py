from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserPermissionsBoundaryRequest(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name (friendly name, not ARN) of the IAM user from which you want to remove the permissions boundary."""


class DeleteUserPermissionsBoundaryRequestDict(TypedDict):
    user_name: str
