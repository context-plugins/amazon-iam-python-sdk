from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionAssociateDelegationRequestRequest(SdkBaseModel):
    action: Literal["AssociateDelegationRequest"] = Field(default="AssociateDelegationRequest", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request to associate."""


class ActionAssociateDelegationRequestRequestDict(TypedDict):
    action: Literal["AssociateDelegationRequest"]
    version: Literal["2010-05-08"]
    delegation_request_id: str
