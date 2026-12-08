from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_aws_identity_and_access_management_operations_api import (
    StateAwsIdentityAndAccessManagementOperationsApiOrStr,
)


class GenerateCredentialReportResponse(SdkBaseModel):
    state: Optional[StateAwsIdentityAndAccessManagementOperationsApiOrStr] = Field(default=UNSET, alias="State")
    """Information about the state of the credential report."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Information about the credential report."""


class GenerateCredentialReportResponseDict(TypedDict):
    state: NotRequired[StateAwsIdentityAndAccessManagementOperationsApiOrStr]
    description: NotRequired[str]
