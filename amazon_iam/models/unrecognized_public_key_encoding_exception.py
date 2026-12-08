from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnrecognizedPublicKeyEncodingException(SdkBaseModel):
    message: Optional[str] = UNSET


class UnrecognizedPublicKeyEncodingExceptionDict(TypedDict):
    message: NotRequired[str]
