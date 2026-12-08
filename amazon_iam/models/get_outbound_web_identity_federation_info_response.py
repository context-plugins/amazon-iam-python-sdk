from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetOutboundWebIdentityFederationInfoResponse(SdkBaseModel):
    issuer_identifier: Optional[str] = Field(default=UNSET, alias="IssuerIdentifier")
    """A unique issuer URL for your Amazon Web Services account that hosts the OpenID Connect (OIDC) discovery endpoints
    at /.well-known/openid-configuration and /.well-known/jwks.json. The OpenID Connect (OIDC) discovery endpoints
    contain verification keys and metadata necessary for token verification."""

    jwt_vending_enabled: Optional[bool] = Field(default=UNSET, alias="JwtVendingEnabled")
    """Indicates whether outbound identity federation is currently enabled for your Amazon Web Services account. When
    true, IAM principals in the account can call the GetWebIdentityToken API to obtain JSON Web Tokens (JWTs) for
    authentication with external services."""


class GetOutboundWebIdentityFederationInfoResponseDict(TypedDict):
    issuer_identifier: NotRequired[str]
    jwt_vending_enabled: NotRequired[bool]
