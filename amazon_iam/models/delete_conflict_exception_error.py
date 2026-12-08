from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class DeleteConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
