from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JwtPayloadSizeExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class JwtPayloadSizeExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
