from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetPolicyRequest(SdkBaseModel):
    action: Literal["GetPolicy"] = Field(default="GetPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the managed policy that you want information about. For more information about
    ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""


class ActionGetPolicyRequestDict(TypedDict):
    action: Literal["GetPolicy"]
    version: Literal["2010-05-08"]
    policy_arn: str
