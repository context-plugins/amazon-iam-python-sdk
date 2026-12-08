from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetUserPolicyRequest(SdkBaseModel):
    action: Literal["GetUserPolicy"] = Field(default="GetUserPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name of the user who the policy is associated with. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy document to get. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class ActionGetUserPolicyRequestDict(TypedDict):
    action: Literal["GetUserPolicy"]
    version: Literal["2010-05-08"]
    user_name: str
    policy_name: str
