from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceUnavailableExceptionError(SdkBaseModel):
    message: str
    """The exception message."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The recommended number of seconds after which the client should retry the request."""


class ServiceUnavailableExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
