from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_descriptor_type import PolicyDescriptorType, PolicyDescriptorTypeDict


class ActionAssumeRootRequest(SdkBaseModel):
    action: Literal["AssumeRoot"] = Field(default="AssumeRoot", alias="Action")
    version: Literal["2011-06-15"] = Field(default="2011-06-15", alias="Version")
    target_principal: str = Field(alias="TargetPrincipal")
    """The member account principal ARN or account ID."""

    task_policy_arn: PolicyDescriptorType = Field(alias="TaskPolicyArn")
    duration_seconds: Optional[int] = Field(default=UNSET, alias="DurationSeconds")
    """The duration, in seconds, of the privileged session. The value can range from 0 seconds up to the maximum session
    duration of 900 seconds (15 minutes). If you specify a value higher than this setting, the operation fails. By
    default, the value is set to 900 seconds."""

    minimum_session_token_size: Optional[int] = Field(default=UNSET, alias="MinimumSessionTokenSize")


class ActionAssumeRootRequestDict(TypedDict):
    action: Literal["AssumeRoot"]
    version: Literal["2011-06-15"]
    target_principal: str
    task_policy_arn: PolicyDescriptorTypeDict
    duration_seconds: NotRequired[int]
    minimum_session_token_size: NotRequired[int]
