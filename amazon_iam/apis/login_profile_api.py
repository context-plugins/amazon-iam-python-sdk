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
from ..errors.create_login_profile_error import CreateLoginProfileErrorBody, create_login_profile_error_mapper
from ..errors.delete_login_profile_error import DeleteLoginProfileErrorBody, delete_login_profile_error_mapper
from ..errors.get_login_profile_error import GetLoginProfileErrorBody, get_login_profile_error_mapper
from ..errors.update_login_profile_error import UpdateLoginProfileErrorBody, update_login_profile_error_mapper
from ..models.action_create_login_profile_request import (
    ActionCreateLoginProfileRequest,
    ActionCreateLoginProfileRequestDict,
)
from ..models.action_delete_login_profile_request import (
    ActionDeleteLoginProfileRequest,
    ActionDeleteLoginProfileRequestDict,
)
from ..models.action_get_login_profile_request import ActionGetLoginProfileRequest, ActionGetLoginProfileRequestDict
from ..models.action_update_login_profile_request import (
    ActionUpdateLoginProfileRequest,
    ActionUpdateLoginProfileRequestDict,
)
from ..server.server import Server


class LoginProfileApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LoginProfileApiWithRawResponse(client, server, auth)

    def create_login_profile(
        self,
        body: ActionCreateLoginProfileRequest | ActionCreateLoginProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a password for the specified IAM user. A password allows an IAM user to access Amazon Web Services
        services through the Amazon Web Services Management Console. You can use the CLI, the Amazon Web Services API,
        or the Users page in the IAM console to create a password for any IAM user. Use ChangePassword to update your
        own existing password in the My Security Credentials page in the Amazon Web Services Management Console. For
        more information about managing passwords, see Managing passwords in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException
                PasswordPolicyViolationException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_login_profile(body, request_options=request_options))

    def delete_login_profile(
        self,
        body: ActionDeleteLoginProfileRequest | ActionDeleteLoginProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the password for the specified IAM user or root user, For more information, see Managing passwords
        for IAM users. You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to delete
        a password for any IAM user. You can use ChangePassword to update, but not delete, your own password in the My
        Security Credentials page in the Amazon Web Services Management Console. Deleting a user's password does not
        prevent a user from accessing Amazon Web Services through the command line interface or the API. To prevent all
        user access, you must also either make any access keys inactive or delete them. For more information about
        making keys inactive or deleting them, see UpdateAccessKey and DeleteAccessKey.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityTemporarilyUnmodifiableException; LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_login_profile(body, request_options=request_options))

    def get_login_profile(
        self,
        body: ActionGetLoginProfileRequest | ActionGetLoginProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the user name for the specified IAM user. A login profile is created when you create a password for
        the user to access the Amazon Web Services Management Console. If the user does not exist or does not have a
        password, the operation returns a 404 (NoSuchEntity) error. If you create an IAM user with access to the
        console, the CreateDate reflects the date you created the initial password for the user. If you create an IAM
        user with programmatic access, and then later add a password for the user to access the Amazon Web Services
        Management Console, the CreateDate reflects the initial password creation date. A user with programmatic access
        does not have a login profile unless you create a password for the user to access the Amazon Web Services
        Management Console.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_login_profile(body, request_options=request_options))

    def update_login_profile(
        self,
        body: ActionUpdateLoginProfileRequest | ActionUpdateLoginProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the password for the specified IAM user. You can use the CLI, the Amazon Web Services API, or the
        Users page in the IAM console to change the password for any IAM user. Use ChangePassword to change your own
        password in the My Security Credentials page in the Amazon Web Services Management Console. For more information
        about modifying passwords, see Managing passwords in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityTemporarilyUnmodifiableException; LimitExceededException NoSuchEntityException
                PasswordPolicyViolationException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_login_profile(body, request_options=request_options))

    @property
    def with_raw_response(self) -> LoginProfileApiWithRawResponse:
        return self._with_raw_response


class AsyncLoginProfileApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLoginProfileApiWithRawResponse(client, server, auth)

    async def create_login_profile(
        self,
        body: ActionCreateLoginProfileRequest | ActionCreateLoginProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a password for the specified IAM user. A password allows an IAM user to access Amazon Web Services
        services through the Amazon Web Services Management Console. You can use the CLI, the Amazon Web Services API,
        or the Users page in the IAM console to create a password for any IAM user. Use ChangePassword to update your
        own existing password in the My Security Credentials page in the Amazon Web Services Management Console. For
        more information about managing passwords, see Managing passwords in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityAlreadyExistsException; LimitExceededException NoSuchEntityException
                PasswordPolicyViolationException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_login_profile(body, request_options=request_options))

    async def delete_login_profile(
        self,
        body: ActionDeleteLoginProfileRequest | ActionDeleteLoginProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the password for the specified IAM user or root user, For more information, see Managing passwords
        for IAM users. You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to delete
        a password for any IAM user. You can use ChangePassword to update, but not delete, your own password in the My
        Security Credentials page in the Amazon Web Services Management Console. Deleting a user's password does not
        prevent a user from accessing Amazon Web Services through the command line interface or the API. To prevent all
        user access, you must also either make any access keys inactive or delete them. For more information about
        making keys inactive or deleting them, see UpdateAccessKey and DeleteAccessKey.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityTemporarilyUnmodifiableException; LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_login_profile(body, request_options=request_options))

    async def get_login_profile(
        self,
        body: ActionGetLoginProfileRequest | ActionGetLoginProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the user name for the specified IAM user. A login profile is created when you create a password for
        the user to access the Amazon Web Services Management Console. If the user does not exist or does not have a
        password, the operation returns a 404 (NoSuchEntity) error. If you create an IAM user with access to the
        console, the CreateDate reflects the date you created the initial password for the user. If you create an IAM
        user with programmatic access, and then later add a password for the user to access the Amazon Web Services
        Management Console, the CreateDate reflects the initial password creation date. A user with programmatic access
        does not have a login profile unless you create a password for the user to access the Amazon Web Services
        Management Console.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_login_profile(body, request_options=request_options))

    async def update_login_profile(
        self,
        body: ActionUpdateLoginProfileRequest | ActionUpdateLoginProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the password for the specified IAM user. You can use the CLI, the Amazon Web Services API, or the
        Users page in the IAM console to change the password for any IAM user. Use ChangePassword to change your own
        password in the My Security Credentials page in the Amazon Web Services Management Console. For more information
        about modifying passwords, see Managing passwords in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EntityTemporarilyUnmodifiableException; LimitExceededException NoSuchEntityException
                PasswordPolicyViolationException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_login_profile(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLoginProfileApiWithRawResponse:
        return self._with_raw_response


class LoginProfileApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_login_profile(
        self,
        body: ActionCreateLoginProfileRequest | ActionCreateLoginProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoginProfileErrorBody]:
        """Creates a password for the specified IAM user. A password allows an IAM user to access Amazon Web Services
        services through the Amazon Web Services Management Console. You can use the CLI, the Amazon Web Services API,
        or the Users page in the IAM console to create a password for any IAM user. Use ChangePassword to update your
        own existing password in the My Security Credentials page in the Amazon Web Services Management Console. For
        more information about managing passwords, see Managing passwords in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLoginProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateLoginProfileRequest | ActionCreateLoginProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_login_profile_error_mapper,
            request_options=request_options,
        )

    def delete_login_profile(
        self,
        body: ActionDeleteLoginProfileRequest | ActionDeleteLoginProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoginProfileErrorBody]:
        """Deletes the password for the specified IAM user or root user, For more information, see Managing passwords
        for IAM users. You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to delete
        a password for any IAM user. You can use ChangePassword to update, but not delete, your own password in the My
        Security Credentials page in the Amazon Web Services Management Console. Deleting a user's password does not
        prevent a user from accessing Amazon Web Services through the command line interface or the API. To prevent all
        user access, you must also either make any access keys inactive or delete them. For more information about
        making keys inactive or deleting them, see UpdateAccessKey and DeleteAccessKey.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLoginProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteLoginProfileRequest | ActionDeleteLoginProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_login_profile_error_mapper,
            request_options=request_options,
        )

    def get_login_profile(
        self,
        body: ActionGetLoginProfileRequest | ActionGetLoginProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLoginProfileErrorBody]:
        """Retrieves the user name for the specified IAM user. A login profile is created when you create a password for
        the user to access the Amazon Web Services Management Console. If the user does not exist or does not have a
        password, the operation returns a 404 (NoSuchEntity) error. If you create an IAM user with access to the
        console, the CreateDate reflects the date you created the initial password for the user. If you create an IAM
        user with programmatic access, and then later add a password for the user to access the Amazon Web Services
        Management Console, the CreateDate reflects the initial password creation date. A user with programmatic access
        does not have a login profile unless you create a password for the user to access the Amazon Web Services
        Management Console.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetLoginProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetLoginProfileRequest | ActionGetLoginProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_login_profile_error_mapper,
            request_options=request_options,
        )

    def update_login_profile(
        self,
        body: ActionUpdateLoginProfileRequest | ActionUpdateLoginProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLoginProfileErrorBody]:
        """Changes the password for the specified IAM user. You can use the CLI, the Amazon Web Services API, or the
        Users page in the IAM console to change the password for any IAM user. Use ChangePassword to change your own
        password in the My Security Credentials page in the Amazon Web Services Management Console. For more information
        about modifying passwords, see Managing passwords in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateLoginProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateLoginProfileRequest | ActionUpdateLoginProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_login_profile_error_mapper,
            request_options=request_options,
        )


class AsyncLoginProfileApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_login_profile(
        self,
        body: ActionCreateLoginProfileRequest | ActionCreateLoginProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoginProfileErrorBody]:
        """Creates a password for the specified IAM user. A password allows an IAM user to access Amazon Web Services
        services through the Amazon Web Services Management Console. You can use the CLI, the Amazon Web Services API,
        or the Users page in the IAM console to create a password for any IAM user. Use ChangePassword to update your
        own existing password in the My Security Credentials page in the Amazon Web Services Management Console. For
        more information about managing passwords, see Managing passwords in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLoginProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateLoginProfileRequest | ActionCreateLoginProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_login_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_login_profile(
        self,
        body: ActionDeleteLoginProfileRequest | ActionDeleteLoginProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoginProfileErrorBody]:
        """Deletes the password for the specified IAM user or root user, For more information, see Managing passwords
        for IAM users. You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to delete
        a password for any IAM user. You can use ChangePassword to update, but not delete, your own password in the My
        Security Credentials page in the Amazon Web Services Management Console. Deleting a user's password does not
        prevent a user from accessing Amazon Web Services through the command line interface or the API. To prevent all
        user access, you must also either make any access keys inactive or delete them. For more information about
        making keys inactive or deleting them, see UpdateAccessKey and DeleteAccessKey.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLoginProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteLoginProfileRequest | ActionDeleteLoginProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_login_profile_error_mapper,
            request_options=request_options,
        )

    async def get_login_profile(
        self,
        body: ActionGetLoginProfileRequest | ActionGetLoginProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLoginProfileErrorBody]:
        """Retrieves the user name for the specified IAM user. A login profile is created when you create a password for
        the user to access the Amazon Web Services Management Console. If the user does not exist or does not have a
        password, the operation returns a 404 (NoSuchEntity) error. If you create an IAM user with access to the
        console, the CreateDate reflects the date you created the initial password for the user. If you create an IAM
        user with programmatic access, and then later add a password for the user to access the Amazon Web Services
        Management Console, the CreateDate reflects the initial password creation date. A user with programmatic access
        does not have a login profile unless you create a password for the user to access the Amazon Web Services
        Management Console.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetLoginProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetLoginProfileRequest | ActionGetLoginProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_login_profile_error_mapper,
            request_options=request_options,
        )

    async def update_login_profile(
        self,
        body: ActionUpdateLoginProfileRequest | ActionUpdateLoginProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLoginProfileErrorBody]:
        """Changes the password for the specified IAM user. You can use the CLI, the Amazon Web Services API, or the
        Users page in the IAM console to change the password for any IAM user. Use ChangePassword to change your own
        password in the My Security Credentials page in the Amazon Web Services Management Console. For more information
        about modifying passwords, see Managing passwords in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateLoginProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateLoginProfileRequest | ActionUpdateLoginProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_login_profile_error_mapper,
            request_options=request_options,
        )
