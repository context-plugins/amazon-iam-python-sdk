from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeletePolicyRequest(SdkBaseModel):
    action: Literal["DeletePolicy"] = Field(default="DeletePolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the IAM policy you want to delete. For more information about ARNs, see Amazon
    Resource Names (ARNs) in the Amazon Web Services General Reference."""


class ActionDeletePolicyRequestDict(TypedDict):
    action: Literal["DeletePolicy"]
    version: Literal["2010-05-08"]
    policy_arn: str
