from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OutboundWebIdentityFederationDisabledExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class OutboundWebIdentityFederationDisabledExceptionErrorDict(TypedDict):
    message: NotRequired[str]
