from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_data import SourceData, SourceDataDict


class Source(SdkBaseModel):
    source_type: Optional[str] = Field(default=UNSET, alias="sourceType")
    """The type of the trust anchor."""

    source_data: Optional[SourceData] = Field(default=UNSET, alias="sourceData")
    """Exactly one member is set."""


class SourceDict(TypedDict):
    source_type: NotRequired[str]
    source_data: NotRequired[SourceDataDict]
