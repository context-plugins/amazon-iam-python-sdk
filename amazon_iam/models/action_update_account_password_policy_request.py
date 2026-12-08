from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUpdateAccountPasswordPolicyRequest(SdkBaseModel):
    action: Literal["UpdateAccountPasswordPolicy"] = Field(default="UpdateAccountPasswordPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    minimum_password_length: Optional[int] = Field(default=UNSET, alias="MinimumPasswordLength")
    """The minimum number of characters allowed in an IAM user password. If you do not specify a value for this
    parameter, then the operation uses the default value of 6."""

    require_symbols: Optional[bool] = Field(default=UNSET, alias="RequireSymbols")
    """Specifies whether IAM user passwords must contain at least one of the following non-alphanumeric characters: ! @
    # $ % ^ & * ( ) _ + - = [ ] { } | ' If you do not specify a value for this parameter, then the operation uses the
    default value of false. The result is that passwords do not require at least one symbol character."""

    require_numbers: Optional[bool] = Field(default=UNSET, alias="RequireNumbers")
    """Specifies whether IAM user passwords must contain at least one numeric character (0 to 9). If you do not specify
    a value for this parameter, then the operation uses the default value of false. The result is that passwords do not
    require at least one numeric character."""

    require_uppercase_characters: Optional[bool] = Field(default=UNSET, alias="RequireUppercaseCharacters")
    """Specifies whether IAM user passwords must contain at least one uppercase character from the ISO basic Latin
    alphabet (A to Z). If you do not specify a value for this parameter, then the operation uses the default value of
    false. The result is that passwords do not require at least one uppercase character."""

    require_lowercase_characters: Optional[bool] = Field(default=UNSET, alias="RequireLowercaseCharacters")
    """Specifies whether IAM user passwords must contain at least one lowercase character from the ISO basic Latin
    alphabet (a to z). If you do not specify a value for this parameter, then the operation uses the default value of
    false. The result is that passwords do not require at least one lowercase character."""

    allow_users_to_change_password: Optional[bool] = Field(default=UNSET, alias="AllowUsersToChangePassword")
    """Allows all IAM users in your account to use the Amazon Web Services Management Console to change their own
    passwords. For more information, see Permitting IAM users to change their own passwords in the IAM User Guide. If
    you do not specify a value for this parameter, then the operation uses the default value of false. The result is
    that IAM users in the account do not automatically have permissions to change their own password."""

    max_password_age: Optional[int] = Field(default=UNSET, alias="MaxPasswordAge")
    """The number of days that an IAM user password is valid. If you do not specify a value for this parameter, then the
    operation uses the default value of 0. The result is that IAM user passwords never expire."""

    password_reuse_prevention: Optional[int] = Field(default=UNSET, alias="PasswordReusePrevention")
    """Specifies the number of previous passwords that IAM users are prevented from reusing. If you do not specify a
    value for this parameter, then the operation uses the default value of 0. The result is that IAM users are not
    prevented from reusing previous passwords."""

    hard_expiry: Optional[bool] = Field(default=UNSET, alias="HardExpiry")
    """Prevents IAM users who are accessing the account via the Amazon Web Services Management Console from setting a
    new console password after their password has expired. The IAM user cannot access the console until an administrator
    resets the password. If you do not specify a value for this parameter, then the operation uses the default value of
    false. The result is that IAM users can change their passwords after they expire and continue to sign in as the
    user. In the Amazon Web Services Management Console, the custom password policy option Allow users to change their
    own password gives IAM users"""


class ActionUpdateAccountPasswordPolicyRequestDict(TypedDict):
    action: Literal["UpdateAccountPasswordPolicy"]
    version: Literal["2010-05-08"]
    minimum_password_length: NotRequired[int]
    require_symbols: NotRequired[bool]
    require_numbers: NotRequired[bool]
    require_uppercase_characters: NotRequired[bool]
    require_lowercase_characters: NotRequired[bool]
    allow_users_to_change_password: NotRequired[bool]
    max_password_age: NotRequired[int]
    password_reuse_prevention: NotRequired[int]
    hard_expiry: NotRequired[bool]
