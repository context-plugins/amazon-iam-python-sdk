from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGenerateCredentialReportRequest(SdkBaseModel):
    action: Literal["GenerateCredentialReport"] = Field(default="GenerateCredentialReport", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionGenerateCredentialReportRequestDict(TypedDict):
    action: Literal["GenerateCredentialReport"]
    version: Literal["2010-05-08"]
