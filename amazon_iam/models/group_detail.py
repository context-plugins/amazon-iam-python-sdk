from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attached_policy import AttachedPolicy, AttachedPolicyDict
from .policy_detail import PolicyDetail, PolicyDetailDict


class GroupDetail(SdkBaseModel):
    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The path to the group. For more information about paths, see IAM identifiers in the IAM User Guide."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The friendly name that identifies the group."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The stable and unique string identifying the group. For more information about IDs, see IAM identifiers in the
    IAM User Guide."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the group was created."""

    group_policy_list: Optional[list[PolicyDetail]] = Field(default=UNSET, alias="GroupPolicyList")
    """A list of the inline policies embedded in the group."""

    attached_managed_policies: Optional[list[AttachedPolicy]] = Field(default=UNSET, alias="AttachedManagedPolicies")
    """A list of the managed policies attached to the group."""


class GroupDetailDict(TypedDict):
    path: NotRequired[str]
    group_name: NotRequired[str]
    group_id: NotRequired[str]
    arn: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    group_policy_list: NotRequired[list[PolicyDetailDict]]
    attached_managed_policies: NotRequired[list[AttachedPolicyDict]]
