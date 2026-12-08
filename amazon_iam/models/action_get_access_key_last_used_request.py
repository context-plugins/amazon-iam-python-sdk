from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetAccessKeyLastUsedRequest(SdkBaseModel):
    action: Literal["GetAccessKeyLastUsed"] = Field(default="GetAccessKeyLastUsed", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    access_key_id: str = Field(alias="AccessKeyId")
    """The identifier of an access key. This parameter allows (through its regex pattern) a string of characters that
    can consist of any upper or lowercased letter or digit."""


class ActionGetAccessKeyLastUsedRequestDict(TypedDict):
    action: Literal["GetAccessKeyLastUsed"]
    version: Literal["2010-05-08"]
    access_key_id: str
