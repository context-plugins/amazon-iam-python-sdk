from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachedPolicy(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The friendly name of the attached policy."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="PolicyArn")


class AttachedPolicyDict(TypedDict):
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
