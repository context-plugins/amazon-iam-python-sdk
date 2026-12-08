from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_id_connect_provider_list_entry import OpenIdConnectProviderListEntry, OpenIdConnectProviderListEntryDict


class ListOpenIdConnectProvidersResponse(SdkBaseModel):
    open_id_connect_provider_list: Optional[list[OpenIdConnectProviderListEntry]] = Field(
        default=UNSET, alias="OpenIDConnectProviderList"
    )
    """The list of IAM OIDC provider resource objects defined in the Amazon Web Services account."""


class ListOpenIdConnectProvidersResponseDict(TypedDict):
    open_id_connect_provider_list: NotRequired[list[OpenIdConnectProviderListEntryDict]]
