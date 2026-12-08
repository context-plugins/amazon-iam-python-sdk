from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionListSamlProvidersRequest(SdkBaseModel):
    action: Literal["ListSAMLProviders"] = Field(default="ListSAMLProviders", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionListSamlProvidersRequestDict(TypedDict):
    action: Literal["ListSAMLProviders"]
    version: Literal["2010-05-08"]
