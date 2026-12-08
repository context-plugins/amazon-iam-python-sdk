from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableOutboundWebIdentityFederationResponse(SdkBaseModel):
    issuer_identifier: Optional[str] = Field(default=UNSET, alias="IssuerIdentifier")
    """A unique issuer URL for your Amazon Web Services account that hosts the OpenID Connect (OIDC) discovery endpoints
    at /.well-known/openid-configuration and /.well-known/jwks.json. The OpenID Connect (OIDC) discovery endpoints
    contain verification keys and metadata necessary for token verification."""


class EnableOutboundWebIdentityFederationResponseDict(TypedDict):
    issuer_identifier: NotRequired[str]
