from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReportGenerationLimitExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ReportGenerationLimitExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
