from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetAccountPasswordPolicyRequest(SdkBaseModel):
    action: Literal["GetAccountPasswordPolicy"] = Field(default="GetAccountPasswordPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionGetAccountPasswordPolicyRequestDict(TypedDict):
    action: Literal["GetAccountPasswordPolicy"]
    version: Literal["2010-05-08"]
