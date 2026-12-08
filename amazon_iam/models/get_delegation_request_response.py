from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delegation_request import DelegationRequest, DelegationRequestDict
from .enums.permission_check_result import PermissionCheckResultOrStr
from .enums.permission_check_status import PermissionCheckStatusOrStr


class GetDelegationRequestResponse(SdkBaseModel):
    delegation_request: Optional[DelegationRequest] = Field(default=UNSET, alias="DelegationRequest")
    permission_check_status: Optional[PermissionCheckStatusOrStr] = Field(default=UNSET, alias="PermissionCheckStatus")
    """The status of the permission check for the delegation request. This value indicates the status of the process to
    check whether the caller has sufficient permissions to cover the requested actions in the delegation request. Since
    this is an asynchronous process, there are three potential values: IN_PROGRESS : The permission check process has
    started. COMPLETED : The permission check process has completed. The PermissionCheckResult will include the result.
    FAILED : The permission check process has failed."""

    permission_check_result: Optional[PermissionCheckResultOrStr] = Field(default=UNSET, alias="PermissionCheckResult")
    """The result of the permission check, indicating whether the caller has sufficient permissions to cover the
    requested permissions. This is an approximate result. ALLOWED : The caller has sufficient permissions cover all the
    requested permissions. DENIED : The caller does not have sufficient permissions to cover all the requested
    permissions. UNSURE : It is not possible to determine whether the caller has all the permissions needed. This output
    is most likely for cases when the caller has permissions with conditions."""


class GetDelegationRequestResponseDict(TypedDict):
    delegation_request: NotRequired[DelegationRequestDict]
    permission_check_status: NotRequired[PermissionCheckStatusOrStr]
    permission_check_result: NotRequired[PermissionCheckResultOrStr]
