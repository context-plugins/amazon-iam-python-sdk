from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NoSuchEntityExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class NoSuchEntityExceptionErrorDict(TypedDict):
    message: NotRequired[str]
