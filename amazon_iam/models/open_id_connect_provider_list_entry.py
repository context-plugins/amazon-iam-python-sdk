from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpenIdConnectProviderListEntry(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")


class OpenIdConnectProviderListEntryDict(TypedDict):
    arn: NotRequired[str]
