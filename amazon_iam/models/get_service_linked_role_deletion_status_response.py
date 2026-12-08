from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deletion_task_failure_reason_type import DeletionTaskFailureReasonType, DeletionTaskFailureReasonTypeDict
from .enums.status_aws_identity_and_access_management_operations_api import (
    StatusAwsIdentityAndAccessManagementOperationsApiOrStr,
)


class GetServiceLinkedRoleDeletionStatusResponse(SdkBaseModel):
    status: StatusAwsIdentityAndAccessManagementOperationsApiOrStr = Field(alias="Status")
    """The status of the deletion."""

    reason: Optional[DeletionTaskFailureReasonType] = Field(default=UNSET, alias="Reason")


class GetServiceLinkedRoleDeletionStatusResponseDict(TypedDict):
    status: StatusAwsIdentityAndAccessManagementOperationsApiOrStr
    reason: NotRequired[DeletionTaskFailureReasonTypeDict]
