from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DuplicateSshPublicKeyExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class DuplicateSshPublicKeyExceptionErrorDict(TypedDict):
    message: NotRequired[str]
