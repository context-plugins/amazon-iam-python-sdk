from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceFailureExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ServiceFailureExceptionErrorDict(TypedDict):
    message: NotRequired[str]
