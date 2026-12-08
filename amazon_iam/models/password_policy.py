from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PasswordPolicy(SdkBaseModel):
    minimum_password_length: Optional[int] = Field(default=UNSET, alias="MinimumPasswordLength")
    """Minimum length to require for IAM user passwords."""

    require_symbols: Optional[bool] = Field(default=UNSET, alias="RequireSymbols")
    """Specifies whether IAM user passwords must contain at least one of the following symbols: ! @ # $ % ^ & * ( ) _ +
    - = [ ] { } | '"""

    require_numbers: Optional[bool] = Field(default=UNSET, alias="RequireNumbers")
    """Specifies whether IAM user passwords must contain at least one numeric character (0 to 9)."""

    require_uppercase_characters: Optional[bool] = Field(default=UNSET, alias="RequireUppercaseCharacters")
    """Specifies whether IAM user passwords must contain at least one uppercase character (A to Z)."""

    require_lowercase_characters: Optional[bool] = Field(default=UNSET, alias="RequireLowercaseCharacters")
    """Specifies whether IAM user passwords must contain at least one lowercase character (a to z)."""

    allow_users_to_change_password: Optional[bool] = Field(default=UNSET, alias="AllowUsersToChangePassword")
    """Specifies whether IAM users are allowed to change their own password. Gives IAM users permissions to
    iam:ChangePassword for only their user and to the iam:GetAccountPasswordPolicy action. This option does not attach a
    permissions policy to each user, rather the permissions are applied at the account-level for all users by IAM."""

    expire_passwords: Optional[bool] = Field(default=UNSET, alias="ExpirePasswords")
    """Indicates whether passwords in the account expire. Returns true if MaxPasswordAge contains a value greater than
    0. Returns false if MaxPasswordAge is 0 or not present."""

    max_password_age: Optional[int] = Field(default=UNSET, alias="MaxPasswordAge")
    """The number of days that an IAM user password is valid."""

    password_reuse_prevention: Optional[int] = Field(default=UNSET, alias="PasswordReusePrevention")
    """Specifies the number of previous passwords that IAM users are prevented from reusing."""

    hard_expiry: Optional[bool] = Field(default=UNSET, alias="HardExpiry")
    """Specifies whether IAM users are prevented from setting a new password via the Amazon Web Services Management
    Console after their password has expired. The IAM user cannot access the console until an administrator resets the
    password. IAM users with iam:ChangePassword permission and active access keys can reset their own expired console
    password using the CLI or API."""


class PasswordPolicyDict(TypedDict):
    minimum_password_length: NotRequired[int]
    require_symbols: NotRequired[bool]
    require_numbers: NotRequired[bool]
    require_uppercase_characters: NotRequired[bool]
    require_lowercase_characters: NotRequired[bool]
    allow_users_to_change_password: NotRequired[bool]
    expire_passwords: NotRequired[bool]
    max_password_age: NotRequired[int]
    password_reuse_prevention: NotRequired[int]
    hard_expiry: NotRequired[bool]
