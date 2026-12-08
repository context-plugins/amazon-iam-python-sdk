from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Position(SdkBaseModel):
    line: Optional[int] = Field(default=UNSET, alias="Line")
    """The line containing the specified position in the document."""

    column: Optional[int] = Field(default=UNSET, alias="Column")
    """The column in the line containing the specified position in the document."""


class PositionDict(TypedDict):
    line: NotRequired[int]
    column: NotRequired[int]
