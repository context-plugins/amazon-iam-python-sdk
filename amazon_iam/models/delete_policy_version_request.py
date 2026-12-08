from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePolicyVersionRequest(SdkBaseModel):
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the IAM policy from which you want to delete a version. For more information
    about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    version_id: str = Field(alias="VersionId")
    """The policy version to delete. This parameter allows (through its regex pattern) a string of characters that
    consists of the lowercase letter 'v' followed by one or two digits, and optionally followed by a period '.' and a
    string of letters and digits. For more information about managed policy versions, see Versioning for managed
    policies in the IAM User Guide."""


class DeletePolicyVersionRequestDict(TypedDict):
    policy_arn: str
    version_id: str
