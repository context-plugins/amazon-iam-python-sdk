from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OutboundWebIdentityFederationDisabledException(SdkBaseModel):
    message: Optional[str] = UNSET


class OutboundWebIdentityFederationDisabledExceptionDict(TypedDict):
    message: NotRequired[str]
