from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saml_provider_list_entry import SamlProviderListEntry, SamlProviderListEntryDict


class ListSamlProvidersResponse(SdkBaseModel):
    saml_provider_list: Optional[list[SamlProviderListEntry]] = Field(default=UNSET, alias="SAMLProviderList")
    """The list of SAML provider resource objects defined in IAM for this Amazon Web Services account."""


class ListSamlProvidersResponseDict(TypedDict):
    saml_provider_list: NotRequired[list[SamlProviderListEntryDict]]
