from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReplacementValueEntry(SdkBaseModel):
    values: list[str] = Field(alias="Values")
    """The list of replacement values for the template parameter."""


class ReplacementValueEntryDict(TypedDict):
    values: list[str]
