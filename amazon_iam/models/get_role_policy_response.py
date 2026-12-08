from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRolePolicyResponse(SdkBaseModel):
    role_name: str = Field(alias="RoleName")
    """The role the policy is associated with."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy."""

    policy_document: str = Field(alias="PolicyDocument")
    """The policy document. IAM stores policies in JSON format. However, resources that were created using
    CloudFormation templates can be formatted in YAML. CloudFormation always converts a YAML policy to JSON format
    before submitting it to IAM."""


class GetRolePolicyResponseDict(TypedDict):
    role_name: str
    policy_name: str
    policy_document: str
