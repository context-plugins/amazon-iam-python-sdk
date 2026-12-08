from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDisableOrganizationsRootSessionsRequest(SdkBaseModel):
    action: Literal["DisableOrganizationsRootSessions"] = Field(
        default="DisableOrganizationsRootSessions", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")


class ActionDisableOrganizationsRootSessionsRequestDict(TypedDict):
    action: Literal["DisableOrganizationsRootSessions"]
    version: Literal["2010-05-08"]
