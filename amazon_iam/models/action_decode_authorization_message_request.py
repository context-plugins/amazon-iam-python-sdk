from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDecodeAuthorizationMessageRequest(SdkBaseModel):
    action: Literal["DecodeAuthorizationMessage"] = Field(default="DecodeAuthorizationMessage", alias="Action")
    version: Literal["2011-06-15"] = Field(default="2011-06-15", alias="Version")
    encoded_message: str = Field(alias="EncodedMessage")
    """The encoded message that was returned with the response."""


class ActionDecodeAuthorizationMessageRequestDict(TypedDict):
    action: Literal["DecodeAuthorizationMessage"]
    version: Literal["2011-06-15"]
    encoded_message: str
