from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdpRejectedClaimExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class IdpRejectedClaimExceptionErrorDict(TypedDict):
    message: NotRequired[str]
