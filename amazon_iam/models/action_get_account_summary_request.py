from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetAccountSummaryRequest(SdkBaseModel):
    action: Literal["GetAccountSummary"] = Field(default="GetAccountSummary", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionGetAccountSummaryRequestDict(TypedDict):
    action: Literal["GetAccountSummary"]
    version: Literal["2010-05-08"]
