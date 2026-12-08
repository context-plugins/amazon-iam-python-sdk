from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_specific_credential import ServiceSpecificCredential, ServiceSpecificCredentialDict


class CreateServiceSpecificCredentialResponse(SdkBaseModel):
    service_specific_credential: Optional[ServiceSpecificCredential] = Field(
        default=UNSET, alias="ServiceSpecificCredential"
    )


class CreateServiceSpecificCredentialResponseDict(TypedDict):
    service_specific_credential: NotRequired[ServiceSpecificCredentialDict]
