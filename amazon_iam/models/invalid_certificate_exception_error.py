from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCertificateExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCertificateExceptionErrorDict(TypedDict):
    message: NotRequired[str]
