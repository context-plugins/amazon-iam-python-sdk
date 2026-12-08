from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ErrorDetails(SdkBaseModel):
    message: str = Field(alias="Message")
    """Detailed information about the reason that the operation failed."""

    code: str = Field(alias="Code")
    """The error code associated with the operation failure."""


class ErrorDetailsDict(TypedDict):
    message: str
    code: str
