from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CredentialReportNotReadyExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class CredentialReportNotReadyExceptionErrorDict(TypedDict):
    message: NotRequired[str]
