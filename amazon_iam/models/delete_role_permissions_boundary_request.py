from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRolePermissionsBoundaryRequest(SdkBaseModel):
    role_name: str = Field(alias="RoleName")
    """The name (friendly name, not ARN) of the IAM role from which you want to remove the permissions boundary."""


class DeleteRolePermissionsBoundaryRequestDict(TypedDict):
    role_name: str
