from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MalformedPolicyDocumentException(SdkBaseModel):
    message: Optional[str] = UNSET


class MalformedPolicyDocumentExceptionDict(TypedDict):
    message: NotRequired[str]
