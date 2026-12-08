from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateDelegationRequestRequest(SdkBaseModel):
    delegation_request_id: str = Field(alias="DelegationRequestId")
    """The unique identifier of the delegation request to associate."""


class AssociateDelegationRequestRequestDict(TypedDict):
    delegation_request_id: str
