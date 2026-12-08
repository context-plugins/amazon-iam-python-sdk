from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteUserPolicyRequest(SdkBaseModel):
    action: Literal["DeleteUserPolicy"] = Field(default="DeleteUserPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name (friendly name, not ARN) identifying the user that the policy is embedded in. This parameter allows
    (through its regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no
    spaces. You can also include any of the following characters: _+=,.@-"""

    policy_name: str = Field(alias="PolicyName")
    """The name identifying the policy document to delete. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""


class ActionDeleteUserPolicyRequestDict(TypedDict):
    action: Literal["DeleteUserPolicy"]
    version: Literal["2010-05-08"]
    user_name: str
    policy_name: str
