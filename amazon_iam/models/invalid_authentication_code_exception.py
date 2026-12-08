from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidAuthenticationCodeException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidAuthenticationCodeExceptionDict(TypedDict):
    message: NotRequired[str]
