from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DecodeAuthorizationMessageRequest(SdkBaseModel):
    encoded_message: str = Field(alias="EncodedMessage")
    """The encoded message that was returned with the response."""


class DecodeAuthorizationMessageRequestDict(TypedDict):
    encoded_message: str
