from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCertificateException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCertificateExceptionDict(TypedDict):
    message: NotRequired[str]
