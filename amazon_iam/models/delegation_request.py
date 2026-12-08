from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .delegation_permission import DelegationPermission, DelegationPermissionDict
from .enums.state import StateOrStr


class DelegationRequest(SdkBaseModel):
    delegation_request_id: Optional[str] = Field(default=UNSET, alias="DelegationRequestId")
    """The unique identifier for the delegation request."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """Amazon Web Services account ID of the owner of the delegation request."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of the delegation request. This is a message that is provided by the Amazon Web Services partner that
    filed the delegation request."""

    request_message: Optional[str] = Field(default=UNSET, alias="RequestMessage")
    """A custom message that is added to the delegation request by the partner. This element is different from the
    Description element such that this is a request specific message injected by the partner. The Description is
    typically a generic explanation of what the delegation request is targeted to do."""

    permissions: Optional[DelegationPermission] = Field(default=UNSET, alias="Permissions")
    permission_policy: Optional[str] = Field(default=UNSET, alias="PermissionPolicy")
    """JSON content of the associated permission policy of this delegation request."""

    role_permission_restriction_arns: Optional[list[str]] = Field(default=UNSET, alias="RolePermissionRestrictionArns")
    """If the PermissionPolicy includes role creation permissions, this element will include the list of permissions
    boundary policies associated with the role creation. See Permissions boundaries for IAM entities for more details
    about IAM permission boundaries."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """ARN of the owner of this delegation request."""

    approver_id: Optional[str] = Field(default=UNSET, alias="ApproverId")
    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The state of this delegation request. See the Understanding the Request Lifecycle for an explanation of how these
    states are transitioned."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTime")
    """The expiry time of this delegation request See the Understanding the Request Lifecycle for details on the life
    time of a delegation request at each state."""

    requestor_id: Optional[str] = Field(default=UNSET, alias="RequestorId")
    """Identity of the requestor of this delegation request. This will be an Amazon Web Services account ID."""

    requestor_name: Optional[str] = Field(default=UNSET, alias="RequestorName")
    """A friendly name of the requestor."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """Creation date (timestamp) of this delegation request."""

    session_duration: Optional[int] = Field(default=UNSET, alias="SessionDuration")
    """The life-time of the requested session credential."""

    redirect_url: Optional[str] = Field(default=UNSET, alias="RedirectUrl")
    """A URL to be redirected to once the delegation request is approved. Partners provide this URL when creating the
    delegation request."""

    notes: Optional[str] = Field(default=UNSET, alias="Notes")
    """Notes added to this delegation request, if this request was updated via the UpdateDelegationRequest API."""

    rejection_reason: Optional[str] = Field(default=UNSET, alias="RejectionReason")
    """Reasons for rejecting this delegation request, if this request was rejected. See also RejectDelegationRequest API
    documentation."""

    only_send_by_owner: Optional[bool] = Field(default=UNSET, alias="OnlySendByOwner")
    """A flag indicating whether the SendDelegationToken must be called by the owner of this delegation request. This is
    set by the requesting partner."""

    updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedTime")
    """Last updated timestamp of the request."""


class DelegationRequestDict(TypedDict):
    delegation_request_id: NotRequired[str]
    owner_account_id: NotRequired[str]
    description: NotRequired[str]
    request_message: NotRequired[str]
    permissions: NotRequired[DelegationPermissionDict]
    permission_policy: NotRequired[str]
    role_permission_restriction_arns: NotRequired[list[str]]
    owner_id: NotRequired[str]
    approver_id: NotRequired[str]
    state: NotRequired[StateOrStr]
    expiration_time: NotRequired[RFC3339DateTime]
    requestor_id: NotRequired[str]
    requestor_name: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    session_duration: NotRequired[int]
    redirect_url: NotRequired[str]
    notes: NotRequired[str]
    rejection_reason: NotRequired[str]
    only_send_by_owner: NotRequired[bool]
    updated_time: NotRequired[RFC3339DateTime]
