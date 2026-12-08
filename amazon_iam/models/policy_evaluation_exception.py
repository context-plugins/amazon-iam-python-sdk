from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyEvaluationException(SdkBaseModel):
    message: Optional[str] = UNSET


class PolicyEvaluationExceptionDict(TypedDict):
    message: NotRequired[str]
