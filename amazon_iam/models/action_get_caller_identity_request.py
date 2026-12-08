from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetCallerIdentityRequest(SdkBaseModel):
    action: Literal["GetCallerIdentity"] = Field(default="GetCallerIdentity", alias="Action")
    version: Literal["2011-06-15"] = Field(default="2011-06-15", alias="Version")


class ActionGetCallerIdentityRequestDict(TypedDict):
    action: Literal["GetCallerIdentity"]
    version: Literal["2011-06-15"]
