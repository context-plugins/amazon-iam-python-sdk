from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key name that can be used to look up or retrieve the associated value. For example, Department or Cost Center
    are common choices."""

    value: str = Field(alias="Value")
    """The value associated with this tag. For example, tags with a key name of Department could have values such as
    Human Resources, Accounting, and Support. Tags with a key name of Cost Center might have values that consist of the
    number associated with the different cost centers in your company. Typically, many resources have tags with the same
    key name but with different values."""


class TagModelDict(TypedDict):
    key: str
    value: str
