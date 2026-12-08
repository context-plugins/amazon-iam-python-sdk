from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionSetDefaultPolicyVersionRequest(SdkBaseModel):
    action: Literal["SetDefaultPolicyVersion"] = Field(default="SetDefaultPolicyVersion", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the IAM policy whose default version you want to set. For more information
    about ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    version_id: str = Field(alias="VersionId")
    """The version of the policy to set as the default (operative) version. For more information about managed policy
    versions, see Versioning for managed policies in the IAM User Guide."""


class ActionSetDefaultPolicyVersionRequestDict(TypedDict):
    action: Literal["SetDefaultPolicyVersion"]
    version: Literal["2010-05-08"]
    policy_arn: str
    version_id: str
