from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceProperty(SdkBaseModel):
    seen_at: Optional[str] = Field(default=UNSET, alias="seenAt")
    """The ISO-8601 time stamp of when the certificate was last used in a temporary credential request."""

    properties: Optional[dict[str, str]] = UNSET
    """A list of instanceProperty objects."""

    failed: Optional[bool] = UNSET
    """Indicates whether the temporary credential request was successful."""


class InstancePropertyDict(TypedDict):
    seen_at: NotRequired[str]
    properties: NotRequired[dict[str, str]]
    failed: NotRequired[bool]
