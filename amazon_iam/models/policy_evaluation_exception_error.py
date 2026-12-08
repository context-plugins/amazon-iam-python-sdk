from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyEvaluationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class PolicyEvaluationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
