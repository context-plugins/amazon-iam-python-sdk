from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePolicyRequest(SdkBaseModel):
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the IAM policy you want to delete. For more information about ARNs, see Amazon
    Resource Names (ARNs) in the Amazon Web Services General Reference."""


class DeletePolicyRequestDict(TypedDict):
    policy_arn: str
