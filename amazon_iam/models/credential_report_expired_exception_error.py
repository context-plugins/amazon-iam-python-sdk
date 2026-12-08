from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CredentialReportExpiredExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class CredentialReportExpiredExceptionErrorDict(TypedDict):
    message: NotRequired[str]
