from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TooManyTagsException(SdkBaseModel):
    message: Optional[str] = UNSET


class TooManyTagsExceptionDict(TypedDict):
    message: NotRequired[str]
