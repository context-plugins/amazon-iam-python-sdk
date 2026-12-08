from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .server_certificate import ServerCertificate, ServerCertificateDict


class GetServerCertificateResponse(SdkBaseModel):
    server_certificate: ServerCertificate = Field(alias="ServerCertificate")


class GetServerCertificateResponseDict(TypedDict):
    server_certificate: ServerCertificateDict
