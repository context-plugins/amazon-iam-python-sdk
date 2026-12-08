from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mapping_rule import MappingRule, MappingRuleDict


class AttributeMapping(SdkBaseModel):
    certificate_field: Optional[str] = Field(default=UNSET, alias="certificateField")
    """Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates."""

    mapping_rules: Optional[list[MappingRule]] = Field(default=UNSET, alias="mappingRules")
    """A list of mapping entries for every supported specifier or sub-field."""


class AttributeMappingDict(TypedDict):
    certificate_field: NotRequired[str]
    mapping_rules: NotRequired[list[MappingRuleDict]]
