from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteAccountPasswordPolicyRequest(SdkBaseModel):
    action: Literal["DeleteAccountPasswordPolicy"] = Field(default="DeleteAccountPasswordPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionDeleteAccountPasswordPolicyRequestDict(TypedDict):
    action: Literal["DeleteAccountPasswordPolicy"]
    version: Literal["2010-05-08"]
