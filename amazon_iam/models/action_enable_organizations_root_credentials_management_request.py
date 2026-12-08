from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionEnableOrganizationsRootCredentialsManagementRequest(SdkBaseModel):
    action: Literal["EnableOrganizationsRootCredentialsManagement"] = Field(
        default="EnableOrganizationsRootCredentialsManagement", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionEnableOrganizationsRootCredentialsManagementRequestDict(TypedDict):
    action: Literal["EnableOrganizationsRootCredentialsManagement"]
    version: Literal["2010-05-08"]
