from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DuplicateSshPublicKeyException(SdkBaseModel):
    message: Optional[str] = UNSET


class DuplicateSshPublicKeyExceptionDict(TypedDict):
    message: NotRequired[str]
