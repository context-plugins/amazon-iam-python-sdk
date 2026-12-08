from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PasswordPolicyViolationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class PasswordPolicyViolationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
