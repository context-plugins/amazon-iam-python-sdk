from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoleUsageType(SdkBaseModel):
    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The name of the Region where the service-linked role is being used."""

    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """The name of the resource that is using the service-linked role."""


class RoleUsageTypeDict(TypedDict):
    region: NotRequired[str]
    resources: NotRequired[list[str]]
