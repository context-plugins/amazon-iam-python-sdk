from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MalformedPolicyDocumentExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class MalformedPolicyDocumentExceptionErrorDict(TypedDict):
    message: NotRequired[str]
