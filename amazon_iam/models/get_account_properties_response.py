from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAccountPropertiesResponse(SdkBaseModel):
    properties: Optional[dict[str, str]] = Field(default=UNSET, alias="Properties")
    """A map of account property key-value pairs. Keys are in the format Namespace/PropertyName."""


class GetAccountPropertiesResponseDict(TypedDict):
    properties: NotRequired[dict[str, str]]
