from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetRolePolicyRequest(SdkBaseModel):
    action: Literal["GetRolePolicy"] = Field(default="GetRolePolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name of the role associated with the policy. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy document to get. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class ActionGetRolePolicyRequestDict(TypedDict):
    action: Literal["GetRolePolicy"]
    version: Literal["2010-05-08"]
    role_name: str
    policy_name: str
