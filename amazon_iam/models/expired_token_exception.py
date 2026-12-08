from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpiredTokenException(SdkBaseModel):
    message: Optional[str] = UNSET


class ExpiredTokenExceptionDict(TypedDict):
    message: NotRequired[str]
