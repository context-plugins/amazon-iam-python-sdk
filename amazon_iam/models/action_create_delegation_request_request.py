from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delegation_permission import DelegationPermission, DelegationPermissionDict


class ActionCreateDelegationRequestRequest(SdkBaseModel):
    action: Literal["CreateDelegationRequest"] = Field(default="CreateDelegationRequest", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """The Amazon Web Services account ID this delegation request is targeted to. If the account ID is not known, this
    parameter can be omitted, resulting in a request that can be associated by any account. If the account ID passed,
    then the created delegation request can only be associated with an identity of that target account."""

    description: str = Field(alias="Description")
    """A description of the delegation request."""

    permissions: DelegationPermission = Field(alias="Permissions")
    request_message: Optional[str] = Field(default=UNSET, alias="RequestMessage")
    """A message explaining the reason for the delegation request. Requesters can utilize this field to add a custom
    note to the delegation request. This field is different from the description such that this is to be utilized for a
    custom messaging on a case-by-case basis. For example, if the current delegation request is in response to a
    previous request being rejected, this explanation can be added to the request via this field."""

    requestor_workflow_id: str = Field(alias="RequestorWorkflowId")
    """The workflow ID associated with the requestor. This is the unique identifier on the partner side that can be used
    to track the progress of the request. IAM maintains a uniqueness check on this workflow id for each request - if a
    workflow id for an existing request is passed, this API call will fail."""

    redirect_url: Optional[str] = Field(default=UNSET, alias="RedirectUrl")
    """The URL to redirect to after the delegation request is processed. This URL is used by the IAM console to show a
    link to the customer to re-load the partner workflow."""

    notification_channel: str = Field(alias="NotificationChannel")
    """The notification channel for updates about the delegation request. At this time,only SNS topic ARNs are accepted
    for notification. This topic ARN must have a resource policy granting SNS:Publish permission to the IAM service
    principal (iam.amazonaws.com). See partner onboarding documentation for more details."""

    session_duration: int = Field(alias="SessionDuration")
    """The duration for which the delegated session should remain active, in seconds. The active time window for the
    session starts when the customer calls the SendDelegationToken API."""

    only_send_by_owner: Optional[bool] = Field(default=UNSET, alias="OnlySendByOwner")
    """Specifies whether the delegation token should only be sent by the owner. This flag prevents any party other than
    the owner from calling SendDelegationToken API for this delegation request. This behavior becomes useful when the
    delegation request owner needs to be present for subsequent partner interactions, but the delegation request was
    sent to a more privileged user for approval due to the owner lacking sufficient delegation permissions."""


class ActionCreateDelegationRequestRequestDict(TypedDict):
    action: Literal["CreateDelegationRequest"]
    version: Literal["2010-05-08"]
    owner_account_id: NotRequired[str]
    description: str
    permissions: DelegationPermissionDict
    request_message: NotRequired[str]
    requestor_workflow_id: str
    redirect_url: NotRequired[str]
    notification_channel: str
    session_duration: int
    only_send_by_owner: NotRequired[bool]
