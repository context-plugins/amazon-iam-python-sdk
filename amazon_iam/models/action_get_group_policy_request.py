from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetGroupPolicyRequest(SdkBaseModel):
    action: Literal["GetGroupPolicy"] = Field(default="GetGroupPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    group_name: str = Field(alias="GroupName")
    """The name of the group the policy is associated with. This parameter allows (through its regex pattern) a string
    of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of
    the following characters: _+=,.@-"""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy document to get. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class ActionGetGroupPolicyRequestDict(TypedDict):
    action: Literal["GetGroupPolicy"]
    version: Literal["2010-05-08"]
    group_name: str
    policy_name: str
