from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionAttachUserPolicyRequest(SdkBaseModel):
    action: Literal["AttachUserPolicy"] = Field(default="AttachUserPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name (friendly name, not ARN) of the IAM user to attach the policy to. This parameter allows (through its
    regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You
    can also include any of the following characters: _+=,.@-"""

    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the IAM policy you want to attach. For more information about ARNs, see Amazon
    Resource Names (ARNs) in the Amazon Web Services General Reference."""


class ActionAttachUserPolicyRequestDict(TypedDict):
    action: Literal["AttachUserPolicy"]
    version: Literal["2010-05-08"]
    user_name: str
    policy_arn: str
