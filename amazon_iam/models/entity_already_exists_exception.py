from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EntityAlreadyExistsException(SdkBaseModel):
    message: Optional[str] = UNSET


class EntityAlreadyExistsExceptionDict(TypedDict):
    message: NotRequired[str]
