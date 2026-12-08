from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateDelegationRequestRequest(SdkBaseModel):
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request to update."""

    notes: Optional[str] = Field(default=UNSET, alias="Notes")
    """Additional notes or comments to add to the delegation request."""


class UpdateDelegationRequestRequestDict(TypedDict):
    delegation_request_id: str
    notes: NotRequired[str]
