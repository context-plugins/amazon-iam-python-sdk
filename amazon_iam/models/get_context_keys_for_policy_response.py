from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetContextKeysForPolicyResponse(SdkBaseModel):
    context_key_names: Optional[list[str]] = Field(default=UNSET, alias="ContextKeyNames")
    """The list of context keys that are referenced in the input policies."""


class GetContextKeysForPolicyResponseDict(TypedDict):
    context_key_names: NotRequired[list[str]]
