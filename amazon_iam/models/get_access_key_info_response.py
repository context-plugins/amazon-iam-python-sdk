from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAccessKeyInfoResponse(SdkBaseModel):
    account: Optional[str] = Field(default=UNSET, alias="Account")
    """The number used to identify the Amazon Web Services account."""


class GetAccessKeyInfoResponseDict(TypedDict):
    account: NotRequired[str]
