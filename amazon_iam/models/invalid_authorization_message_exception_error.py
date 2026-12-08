from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidAuthorizationMessageExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidAuthorizationMessageExceptionErrorDict(TypedDict):
    message: NotRequired[str]
