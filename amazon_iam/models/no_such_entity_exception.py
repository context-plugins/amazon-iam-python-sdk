from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NoSuchEntityException(SdkBaseModel):
    message: Optional[str] = UNSET


class NoSuchEntityExceptionDict(TypedDict):
    message: NotRequired[str]
