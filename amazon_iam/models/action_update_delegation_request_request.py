from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUpdateDelegationRequestRequest(SdkBaseModel):
    action: Literal["UpdateDelegationRequest"] = Field(default="UpdateDelegationRequest", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request to update."""

    notes: Optional[str] = Field(default=UNSET, alias="Notes")
    """Additional notes or comments to add to the delegation request."""


class ActionUpdateDelegationRequestRequestDict(TypedDict):
    action: Literal["UpdateDelegationRequest"]
    version: Literal["2010-05-08"]
    delegation_request_id: str
    notes: NotRequired[str]
