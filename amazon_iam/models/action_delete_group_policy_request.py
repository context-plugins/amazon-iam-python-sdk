from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteGroupPolicyRequest(SdkBaseModel):
    action: Literal["DeleteGroupPolicy"] = Field(default="DeleteGroupPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    group_name: str = Field(alias="GroupName")
    """The name (friendly name, not ARN) identifying the group that the policy is embedded in. This parameter allows
    (through its regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no
    spaces. You can also include any of the following characters: _+=,.@-"""

    policy_name: str = Field(alias="PolicyName")
    """The name identifying the policy document to delete. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""


class ActionDeleteGroupPolicyRequestDict(TypedDict):
    action: Literal["DeleteGroupPolicy"]
    version: Literal["2010-05-08"]
    group_name: str
    policy_name: str
