from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionListOrganizationsFeaturesRequest(SdkBaseModel):
    action: Literal["ListOrganizationsFeatures"] = Field(default="ListOrganizationsFeatures", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionListOrganizationsFeaturesRequestDict(TypedDict):
    action: Literal["ListOrganizationsFeatures"]
    version: Literal["2010-05-08"]
