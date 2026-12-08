from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDisableOrganizationsRootCredentialsManagementRequest(SdkBaseModel):
    action: Literal["DisableOrganizationsRootCredentialsManagement"] = Field(
        default="DisableOrganizationsRootCredentialsManagement", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionDisableOrganizationsRootCredentialsManagementRequestDict(TypedDict):
    action: Literal["DisableOrganizationsRootCredentialsManagement"]
    version: Literal["2010-05-08"]
