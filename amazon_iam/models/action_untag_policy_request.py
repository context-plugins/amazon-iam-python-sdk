from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUntagPolicyRequest(SdkBaseModel):
    action: Literal["UntagPolicy"] = Field(default="UntagPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    policy_arn: str = Field(alias="PolicyArn")
    """The ARN of the IAM customer managed policy from which you want to remove tags. This parameter allows (through its
    regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You
    can also include any of the following characters: _+=,.@-"""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of key names as a simple array of strings. The tags with matching keys are removed from the specified
    policy."""


class ActionUntagPolicyRequestDict(TypedDict):
    action: Literal["UntagPolicy"]
    version: Literal["2010-05-08"]
    policy_arn: str
    tag_keys: list[str]
