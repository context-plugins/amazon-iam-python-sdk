from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteServiceLinkedRoleRequest(SdkBaseModel):
    action: Literal["DeleteServiceLinkedRole"] = Field(default="DeleteServiceLinkedRole", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name of the service-linked role to be deleted."""


class ActionDeleteServiceLinkedRoleRequestDict(TypedDict):
    action: Literal["DeleteServiceLinkedRole"]
    version: Literal["2010-05-08"]
    role_name: str
