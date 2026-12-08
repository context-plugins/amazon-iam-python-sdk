from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.entity_type import EntityTypeOrStr
from .enums.policy_type import PolicyTypeOrStr


class PolicyGrantingServiceAccess(SdkBaseModel):
    policy_name: str = Field(alias="PolicyName")
    """The policy name."""

    policy_type: PolicyTypeOrStr = Field(alias="PolicyType")
    """The policy type. For more information about these policy types, see Managed policies and inline policies in the
    IAM User Guide."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="PolicyArn")
    entity_type: Optional[EntityTypeOrStr] = Field(default=UNSET, alias="EntityType")
    """The type of entity (user or role) that used the policy to access the service to which the inline policy is
    attached. This field is null for managed policies. For more information about these policy types, see Managed
    policies and inline policies in the IAM User Guide."""

    entity_name: Optional[str] = Field(default=UNSET, alias="EntityName")
    """The name of the entity (user or role) to which the inline policy is attached. This field is null for managed
    policies. For more information about these policy types, see Managed policies and inline policies in the IAM User
    Guide."""


class PolicyGrantingServiceAccessDict(TypedDict):
    policy_name: str
    policy_type: PolicyTypeOrStr
    policy_arn: NotRequired[str]
    entity_type: NotRequired[EntityTypeOrStr]
    entity_name: NotRequired[str]
