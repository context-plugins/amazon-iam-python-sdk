from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDelegationRequestResponse(SdkBaseModel):
    console_deep_link: Optional[str] = Field(default=UNSET, alias="ConsoleDeepLink")
    """A deep link URL to the Amazon Web Services Management Console for managing the delegation request. For a console
    based workflow, partners should redirect the customer to this URL. If the customer is not logged in to any Amazon
    Web Services account, the Amazon Web Services workflow will automatically direct the customer to log in and then
    display the delegation request approval page."""

    delegation_request_id: Optional[str] = Field(default=UNSET, alias="DelegationRequestId")
    """The unique identifier for the created delegation request."""


class CreateDelegationRequestResponseDict(TypedDict):
    console_deep_link: NotRequired[str]
    delegation_request_id: NotRequired[str]
