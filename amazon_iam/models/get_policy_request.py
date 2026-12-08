from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPolicyRequest(SdkBaseModel):
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the managed policy that you want information about. For more information about
    ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""


class GetPolicyRequestDict(TypedDict):
    policy_arn: str
