from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetAccountPropertiesRequest(SdkBaseModel):
    action: Literal["GetAccountProperties"] = Field(default="GetAccountProperties", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionGetAccountPropertiesRequestDict(TypedDict):
    action: Literal["GetAccountProperties"]
    version: Literal["2010-05-08"]
