from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceFailureException(SdkBaseModel):
    message: Optional[str] = UNSET


class ServiceFailureExceptionDict(TypedDict):
    message: NotRequired[str]
