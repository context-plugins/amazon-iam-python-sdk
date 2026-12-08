from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .mapping_rule import MappingRule, MappingRuleDict


class ProfilesMappingsRequest(SdkBaseModel):
    certificate_field: str = Field(alias="certificateField")
    """Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates."""

    mapping_rules: list[MappingRule] = Field(alias="mappingRules")
    """A list of mapping entries for every supported specifier or sub-field."""


class ProfilesMappingsRequestDict(TypedDict):
    certificate_field: str
    mapping_rules: list[MappingRuleDict]
