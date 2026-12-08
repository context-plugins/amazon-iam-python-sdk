from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionPutAccountPropertiesRequest(SdkBaseModel):
    action: Literal["PutAccountProperties"] = Field(default="PutAccountProperties", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    properties: dict[str, str] = Field(alias="Properties")
    """A map of property key-value pairs to set. All keys must belong to the same namespace. Each key uses the format
    Namespace/PropertyName. The key must contain exactly one / separating the namespace from the property name, and
    cannot start or end with /. The service validates each value based on the property key's expected type. For example,
    boolean properties expect true or false."""


class ActionPutAccountPropertiesRequestDict(TypedDict):
    action: Literal["PutAccountProperties"]
    version: Literal["2010-05-08"]
    properties: dict[str, str]
