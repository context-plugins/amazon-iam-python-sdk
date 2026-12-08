from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionDisabledExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class RegionDisabledExceptionErrorDict(TypedDict):
    message: NotRequired[str]
