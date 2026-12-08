from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DecodeAuthorizationMessageResponse(SdkBaseModel):
    decoded_message: Optional[str] = Field(default=UNSET, alias="DecodedMessage")
    """The API returns a response with the decoded message."""


class DecodeAuthorizationMessageResponseDict(TypedDict):
    decoded_message: NotRequired[str]
