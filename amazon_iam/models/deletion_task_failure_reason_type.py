from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role_usage_type import RoleUsageType, RoleUsageTypeDict


class DeletionTaskFailureReasonType(SdkBaseModel):
    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """A short description of the reason that the service-linked role deletion failed."""

    role_usage_list: Optional[list[RoleUsageType]] = Field(default=UNSET, alias="RoleUsageList")
    """A list of objects that contains details about the service-linked role deletion failure, if that information is
    returned by the service. If the service-linked role has active sessions or if any resources that were used by the
    role have not been deleted from the linked service, the role can't be deleted. This parameter includes a list of the
    resources that are associated with the role and the Region in which the resources are being used."""


class DeletionTaskFailureReasonTypeDict(TypedDict):
    reason: NotRequired[str]
    role_usage_list: NotRequired[list[RoleUsageTypeDict]]
