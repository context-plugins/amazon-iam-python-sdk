from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteConflictException(SdkBaseModel):
    message: Optional[str] = UNSET


class DeleteConflictExceptionDict(TypedDict):
    message: NotRequired[str]
