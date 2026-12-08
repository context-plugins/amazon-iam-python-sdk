from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnmodifiableEntityException(SdkBaseModel):
    message: Optional[str] = UNSET


class UnmodifiableEntityExceptionDict(TypedDict):
    message: NotRequired[str]
