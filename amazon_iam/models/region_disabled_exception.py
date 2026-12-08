from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionDisabledException(SdkBaseModel):
    message: Optional[str] = UNSET


class RegionDisabledExceptionDict(TypedDict):
    message: NotRequired[str]
