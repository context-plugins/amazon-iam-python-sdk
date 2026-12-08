from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FeatureEnabledExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class FeatureEnabledExceptionErrorDict(TypedDict):
    message: NotRequired[str]
