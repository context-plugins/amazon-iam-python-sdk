from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://iam.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsIdentityAndAccessManagementCrlApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://rolesanywhere.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsIdentityAndAccessManagementCrlApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class SecondaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://sts.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class SecondaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_aws_identity_and_access_management_crl_api: DefaultAwsIdentityAndAccessManagementCrlApiConfig = Field(
        default_factory=DefaultAwsIdentityAndAccessManagementCrlApiConfig
    )
    secondary: SecondaryConfig = Field(default_factory=SecondaryConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_aws_identity_and_access_management_crl_api: NotRequired[
        DefaultAwsIdentityAndAccessManagementCrlApiConfigDict
    ]
    secondary: NotRequired[SecondaryConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
