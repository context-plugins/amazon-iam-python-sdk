from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MappingRule(SdkBaseModel):
    specifier: str
    """Specifier within a certificate field, such as CN, OU, or UID from the Subject field."""


class MappingRuleDict(TypedDict):
    specifier: str
