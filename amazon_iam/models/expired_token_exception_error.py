from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpiredTokenExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ExpiredTokenExceptionErrorDict(TypedDict):
    message: NotRequired[str]
