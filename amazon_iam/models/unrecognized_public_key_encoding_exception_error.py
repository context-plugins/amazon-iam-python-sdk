from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnrecognizedPublicKeyEncodingExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class UnrecognizedPublicKeyEncodingExceptionErrorDict(TypedDict):
    message: NotRequired[str]
