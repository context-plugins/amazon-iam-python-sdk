from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.delete_account_password_policy_error import (
    DeleteAccountPasswordPolicyErrorBody,
    delete_account_password_policy_error_mapper,
)
from ..errors.get_account_password_policy_error import (
    GetAccountPasswordPolicyErrorBody,
    get_account_password_policy_error_mapper,
)
from ..errors.update_account_password_policy_error import (
    UpdateAccountPasswordPolicyErrorBody,
    update_account_password_policy_error_mapper,
)
from ..models.action_delete_account_password_policy_request import (
    ActionDeleteAccountPasswordPolicyRequest,
    ActionDeleteAccountPasswordPolicyRequestDict,
)
from ..models.action_get_account_password_policy_request import (
    ActionGetAccountPasswordPolicyRequest,
    ActionGetAccountPasswordPolicyRequestDict,
)
from ..models.action_update_account_password_policy_request import (
    ActionUpdateAccountPasswordPolicyRequest,
    ActionUpdateAccountPasswordPolicyRequestDict,
)
from ..server.server import Server


class AccountPasswordPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountPasswordPolicyWithRawResponse(client, server, auth)

    def delete_account_password_policy(
        self,
        body: ActionDeleteAccountPasswordPolicyRequest | ActionDeleteAccountPasswordPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the password policy for the Amazon Web Services account. There are no parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_account_password_policy(body, request_options=request_options))

    def get_account_password_policy(
        self,
        body: ActionGetAccountPasswordPolicyRequest | ActionGetAccountPasswordPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the password policy for the Amazon Web Services account. This tells you the complexity requirements
        and mandatory rotation periods for the IAM user passwords in your account. For more information about using a
        password policy, see Managing an IAM password policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_account_password_policy(body, request_options=request_options))

    def update_account_password_policy(
        self,
        body: ActionUpdateAccountPasswordPolicyRequest | ActionUpdateAccountPasswordPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the password policy settings for the Amazon Web Services account. This operation does not support
        partial updates. No parameters are required, but if you do not specify a parameter, that parameter's value
        reverts to its default value. See the Request Parameters section for each parameter's default value. Also note
        that some parameters do not allow the default parameter to be explicitly set. Instead, to invoke the default
        value, do not include that parameter when you invoke the operation. For more information about using a password
        policy, see Managing an IAM password policy in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException MalformedPolicyDocumentException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_account_password_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AccountPasswordPolicyWithRawResponse:
        return self._with_raw_response


class AsyncAccountPasswordPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountPasswordPolicyWithRawResponse(client, server, auth)

    async def delete_account_password_policy(
        self,
        body: ActionDeleteAccountPasswordPolicyRequest | ActionDeleteAccountPasswordPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the password policy for the Amazon Web Services account. There are no parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_account_password_policy(body, request_options=request_options)
        )

    async def get_account_password_policy(
        self,
        body: ActionGetAccountPasswordPolicyRequest | ActionGetAccountPasswordPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the password policy for the Amazon Web Services account. This tells you the complexity requirements
        and mandatory rotation periods for the IAM user passwords in your account. For more information about using a
        password policy, see Managing an IAM password policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_account_password_policy(body, request_options=request_options))

    async def update_account_password_policy(
        self,
        body: ActionUpdateAccountPasswordPolicyRequest | ActionUpdateAccountPasswordPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the password policy settings for the Amazon Web Services account. This operation does not support
        partial updates. No parameters are required, but if you do not specify a parameter, that parameter's value
        reverts to its default value. See the Request Parameters section for each parameter's default value. Also note
        that some parameters do not allow the default parameter to be explicitly set. Instead, to invoke the default
        value, do not include that parameter when you invoke the operation. For more information about using a password
        policy, see Managing an IAM password policy in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException MalformedPolicyDocumentException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_account_password_policy(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAccountPasswordPolicyWithRawResponse:
        return self._with_raw_response


class AccountPasswordPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_account_password_policy(
        self,
        body: ActionDeleteAccountPasswordPolicyRequest | ActionDeleteAccountPasswordPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccountPasswordPolicyErrorBody]:
        """Deletes the password policy for the Amazon Web Services account. There are no parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAccountPasswordPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteAccountPasswordPolicyRequest | ActionDeleteAccountPasswordPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_account_password_policy_error_mapper,
            request_options=request_options,
        )

    def get_account_password_policy(
        self,
        body: ActionGetAccountPasswordPolicyRequest | ActionGetAccountPasswordPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountPasswordPolicyErrorBody]:
        """Retrieves the password policy for the Amazon Web Services account. This tells you the complexity requirements
        and mandatory rotation periods for the IAM user passwords in your account. For more information about using a
        password policy, see Managing an IAM password policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccountPasswordPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAccountPasswordPolicyRequest | ActionGetAccountPasswordPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_account_password_policy_error_mapper,
            request_options=request_options,
        )

    def update_account_password_policy(
        self,
        body: ActionUpdateAccountPasswordPolicyRequest | ActionUpdateAccountPasswordPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAccountPasswordPolicyErrorBody]:
        """Updates the password policy settings for the Amazon Web Services account. This operation does not support
        partial updates. No parameters are required, but if you do not specify a parameter, that parameter's value
        reverts to its default value. See the Request Parameters section for each parameter's default value. Also note
        that some parameters do not allow the default parameter to be explicitly set. Instead, to invoke the default
        value, do not include that parameter when you invoke the operation. For more information about using a password
        policy, see Managing an IAM password policy in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAccountPasswordPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateAccountPasswordPolicyRequest | ActionUpdateAccountPasswordPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_account_password_policy_error_mapper,
            request_options=request_options,
        )


class AsyncAccountPasswordPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_account_password_policy(
        self,
        body: ActionDeleteAccountPasswordPolicyRequest | ActionDeleteAccountPasswordPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccountPasswordPolicyErrorBody]:
        """Deletes the password policy for the Amazon Web Services account. There are no parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAccountPasswordPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteAccountPasswordPolicyRequest | ActionDeleteAccountPasswordPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_account_password_policy_error_mapper,
            request_options=request_options,
        )

    async def get_account_password_policy(
        self,
        body: ActionGetAccountPasswordPolicyRequest | ActionGetAccountPasswordPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountPasswordPolicyErrorBody]:
        """Retrieves the password policy for the Amazon Web Services account. This tells you the complexity requirements
        and mandatory rotation periods for the IAM user passwords in your account. For more information about using a
        password policy, see Managing an IAM password policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetAccountPasswordPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetAccountPasswordPolicyRequest | ActionGetAccountPasswordPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_account_password_policy_error_mapper,
            request_options=request_options,
        )

    async def update_account_password_policy(
        self,
        body: ActionUpdateAccountPasswordPolicyRequest | ActionUpdateAccountPasswordPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAccountPasswordPolicyErrorBody]:
        """Updates the password policy settings for the Amazon Web Services account. This operation does not support
        partial updates. No parameters are required, but if you do not specify a parameter, that parameter's value
        reverts to its default value. See the Request Parameters section for each parameter's default value. Also note
        that some parameters do not allow the default parameter to be explicitly set. Instead, to invoke the default
        value, do not include that parameter when you invoke the operation. For more information about using a password
        policy, see Managing an IAM password policy in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAccountPasswordPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateAccountPasswordPolicyRequest | ActionUpdateAccountPasswordPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_account_password_policy_error_mapper,
            request_options=request_options,
        )
