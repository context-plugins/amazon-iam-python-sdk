from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetCredentialReportRequest(SdkBaseModel):
    action: Literal["GetCredentialReport"] = Field(default="GetCredentialReport", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionGetCredentialReportRequestDict(TypedDict):
    action: Literal["GetCredentialReport"]
    version: Literal["2010-05-08"]
