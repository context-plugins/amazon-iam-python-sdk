from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetAccessKeyInfoRequest(SdkBaseModel):
    action: Literal["GetAccessKeyInfo"] = Field(default="GetAccessKeyInfo", alias="Action")
    version: Literal["2011-06-15"] = Field(default="2011-06-15", alias="Version")
    access_key_id: str = Field(alias="AccessKeyId")
    """The identifier of an access key. This parameter allows (through its regex pattern) a string of characters that
    can consist of any upper- or lowercase letter or digit."""


class ActionGetAccessKeyInfoRequestDict(TypedDict):
    action: Literal["GetAccessKeyInfo"]
    version: Literal["2011-06-15"]
    access_key_id: str
