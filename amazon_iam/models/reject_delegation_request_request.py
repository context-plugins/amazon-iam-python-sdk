from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RejectDelegationRequestRequest(SdkBaseModel):
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request to reject."""

    notes: Optional[str] = Field(default=UNSET, alias="Notes")
    """Optional notes explaining the reason for rejecting the delegation request."""


class RejectDelegationRequestRequestDict(TypedDict):
    delegation_request_id: str
    notes: NotRequired[str]
