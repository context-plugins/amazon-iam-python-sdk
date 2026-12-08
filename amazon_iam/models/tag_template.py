from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagTemplate(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key name of the tag."""

    value: str = Field(alias="Value")
    """The value associated with the tag key."""


class TagTemplateDict(TypedDict):
    key: str
    value: str
