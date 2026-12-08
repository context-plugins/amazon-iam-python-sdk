from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidAuthenticationCodeExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidAuthenticationCodeExceptionErrorDict(TypedDict):
    message: NotRequired[str]
