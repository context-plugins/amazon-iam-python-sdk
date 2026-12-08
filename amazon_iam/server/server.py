from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_aws_identity_and_access_management_crl_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_identity_and_access_management_crl_api.resolve(path)

    def secondary(self, path: str) -> UrlTemplate:
        return self.config.secondary.resolve(path)
