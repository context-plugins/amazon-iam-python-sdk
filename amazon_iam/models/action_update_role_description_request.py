from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUpdateRoleDescriptionRequest(SdkBaseModel):
    action: Literal["UpdateRoleDescription"] = Field(default="UpdateRoleDescription", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name of the role that you want to modify."""

    description: str = Field(alias="Description")
    """The new description that you want to apply to the specified role."""


class ActionUpdateRoleDescriptionRequestDict(TypedDict):
    action: Literal["UpdateRoleDescription"]
    version: Literal["2010-05-08"]
    role_name: str
    description: str
