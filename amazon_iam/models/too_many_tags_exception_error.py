from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TooManyTagsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class TooManyTagsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
