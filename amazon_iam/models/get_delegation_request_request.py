from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDelegationRequestRequest(SdkBaseModel):
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request to retrieve."""

    delegation_permission_check: Optional[bool] = Field(default=UNSET, alias="DelegationPermissionCheck")
    """Specifies whether to perform a permission check for the delegation request. If set to true, the
    GetDelegationRequest API call will start a permission check process. This process calculates whether the caller has
    sufficient permissions to cover the asks from this delegation request. Setting this parameter to true does not
    guarantee an answer in the response. See the PermissionCheckStatus and the PermissionCheckResult response attributes
    for further details."""


class GetDelegationRequestRequestDict(TypedDict):
    delegation_request_id: str
    delegation_permission_check: NotRequired[bool]
