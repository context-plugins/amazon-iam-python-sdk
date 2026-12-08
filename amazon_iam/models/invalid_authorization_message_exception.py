from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidAuthorizationMessageException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidAuthorizationMessageExceptionDict(TypedDict):
    message: NotRequired[str]
