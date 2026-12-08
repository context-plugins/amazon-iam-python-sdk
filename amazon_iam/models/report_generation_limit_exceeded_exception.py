from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReportGenerationLimitExceededException(SdkBaseModel):
    message: Optional[str] = UNSET


class ReportGenerationLimitExceededExceptionDict(TypedDict):
    message: NotRequired[str]
