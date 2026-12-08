from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class PolicyParameter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the policy parameter."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The allowed values for the policy parameter."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The data type of the policy parameter value."""


class PolicyParameterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]
    type_: NotRequired[TypeOrStr]
