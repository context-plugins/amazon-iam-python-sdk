from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnmodifiableEntityExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class UnmodifiableEntityExceptionErrorDict(TypedDict):
    message: NotRequired[str]
