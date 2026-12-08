from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpiredTradeInTokenExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ExpiredTradeInTokenExceptionErrorDict(TypedDict):
    message: NotRequired[str]
