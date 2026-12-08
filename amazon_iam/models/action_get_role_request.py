from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetRoleRequest(SdkBaseModel):
    action: Literal["GetRole"] = Field(default="GetRole", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name of the IAM role to get information about. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""


class ActionGetRoleRequestDict(TypedDict):
    action: Literal["GetRole"]
    version: Literal["2010-05-08"]
    role_name: str
