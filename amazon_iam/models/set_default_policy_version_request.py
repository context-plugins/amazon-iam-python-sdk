from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetDefaultPolicyVersionRequest(SdkBaseModel):
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the IAM policy whose default version you want to set. For more information
    about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    version_id: str = Field(alias="VersionId")
    """The version of the policy to set as the default (operative) version. For more information about managed policy
    versions, see Versioning for managed policies in the IAM User Guide."""


class SetDefaultPolicyVersionRequestDict(TypedDict):
    policy_arn: str
    version_id: str
