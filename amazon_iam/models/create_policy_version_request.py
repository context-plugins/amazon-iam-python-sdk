from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePolicyVersionRequest(SdkBaseModel):
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the IAM policy to which you want to add a new version. For more information
    about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    policy_document: str = Field(alias="PolicyDocument")
    """The JSON policy document that you want to use as the content for this new version of the policy. You must provide
    policies in JSON format in IAM. However, for CloudFormation templates formatted in YAML, you can provide the policy
    in JSON or YAML format. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM. The
    maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To
    view the maximum character counts of a managed policy with no whitespaces, see IAM and STS character quotas. The
    regex pattern used to v"""

    set_as_default: Optional[bool] = Field(default=UNSET, alias="SetAsDefault")
    """Specifies whether to set this version as the policy's default version. When this parameter is true, the new
    policy version becomes the operative version. That is, it becomes the version that is in effect for the IAM users,
    groups, and roles that the policy is attached to. For more information about managed policy versions, see Versioning
    for managed policies in the IAM User Guide."""


class CreatePolicyVersionRequestDict(TypedDict):
    policy_arn: str
    policy_document: str
    set_as_default: NotRequired[bool]
