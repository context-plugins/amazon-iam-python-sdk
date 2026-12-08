from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidUserTypeExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidUserTypeExceptionErrorDict(TypedDict):
    message: NotRequired[str]
