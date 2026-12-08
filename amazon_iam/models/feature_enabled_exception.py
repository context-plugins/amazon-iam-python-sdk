from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FeatureEnabledException(SdkBaseModel):
    message: Optional[str] = UNSET


class FeatureEnabledExceptionDict(TypedDict):
    message: NotRequired[str]
