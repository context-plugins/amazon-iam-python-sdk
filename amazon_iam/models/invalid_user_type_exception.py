from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidUserTypeException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidUserTypeExceptionDict(TypedDict):
    message: NotRequired[str]
