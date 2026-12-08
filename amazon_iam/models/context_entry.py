from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.context_key_type import ContextKeyTypeOrStr


class ContextEntry(SdkBaseModel):
    context_key_name: Optional[str] = Field(default=UNSET, alias="ContextKeyName")
    """The full name of a condition context key, including the service prefix. For example, aws:SourceIp or
    s3:VersionId."""

    context_key_values: Optional[list[str]] = Field(default=UNSET, alias="ContextKeyValues")
    """The value (or values, if the condition context key supports multiple values) to provide to the simulation when
    the key is referenced by a Condition element in an input policy."""

    context_key_type: Optional[ContextKeyTypeOrStr] = Field(default=UNSET, alias="ContextKeyType")
    """The data type of the value (or values) specified in the ContextKeyValues parameter."""


class ContextEntryDict(TypedDict):
    context_key_name: NotRequired[str]
    context_key_values: NotRequired[list[str]]
    context_key_type: NotRequired[ContextKeyTypeOrStr]
