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
from ..errors.create_instance_profile_error import CreateInstanceProfileErrorBody, create_instance_profile_error_mapper
from ..errors.delete_instance_profile_error import DeleteInstanceProfileErrorBody, delete_instance_profile_error_mapper
from ..errors.get_instance_profile_error import GetInstanceProfileErrorBody, get_instance_profile_error_mapper
from ..errors.list_instance_profiles_error import ListInstanceProfilesErrorBody, list_instance_profiles_error_mapper
from ..errors.list_instance_profiles_for_role_error import (
    ListInstanceProfilesForRoleErrorBody,
    list_instance_profiles_for_role_error_mapper,
)
from ..errors.tag_instance_profile_error import TagInstanceProfileErrorBody, tag_instance_profile_error_mapper
from ..errors.untag_instance_profile_error import UntagInstanceProfileErrorBody, untag_instance_profile_error_mapper
from ..models.action_create_instance_profile_request import (
    ActionCreateInstanceProfileRequest,
    ActionCreateInstanceProfileRequestDict,
)
from ..models.action_delete_instance_profile_request import (
    ActionDeleteInstanceProfileRequest,
    ActionDeleteInstanceProfileRequestDict,
)
from ..models.action_get_instance_profile_request import (
    ActionGetInstanceProfileRequest,
    ActionGetInstanceProfileRequestDict,
)
from ..models.action_list_instance_profiles_for_role_request import (
    ActionListInstanceProfilesForRoleRequest,
    ActionListInstanceProfilesForRoleRequestDict,
)
from ..models.action_list_instance_profiles_request import (
    ActionListInstanceProfilesRequest,
    ActionListInstanceProfilesRequestDict,
)
from ..models.action_tag_instance_profile_request import (
    ActionTagInstanceProfileRequest,
    ActionTagInstanceProfileRequestDict,
)
from ..models.action_untag_instance_profile_request import (
    ActionUntagInstanceProfileRequest,
    ActionUntagInstanceProfileRequestDict,
)
from ..server.server import Server


class InstanceProfileApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstanceProfileApiWithRawResponse(client, server, auth)

    def create_instance_profile(
        self,
        body: ActionCreateInstanceProfileRequest | ActionCreateInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new instance profile. For information about instance profiles, see Using roles for applications on
        Amazon EC2 in the IAM User Guide, and Instance profiles in the Amazon EC2 User Guide. For information about the
        number of instance profiles you can create, see IAM object quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_instance_profile(body, request_options=request_options))

    def delete_instance_profile(
        self,
        body: ActionDeleteInstanceProfileRequest | ActionDeleteInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified instance profile. The instance profile must not have an associated role. Make sure that
        you do not have any Amazon EC2 instances running with the instance profile you are about to delete. Deleting a
        role or instance profile that is associated with a running instance will break any applications running on the
        instance. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_instance_profile(body, request_options=request_options))

    def get_instance_profile(
        self,
        body: ActionGetInstanceProfileRequest | ActionGetInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified instance profile, including the instance profile's path, GUID, ARN,
        and role. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_instance_profile(body, request_options=request_options))

    def list_instance_profiles(
        self,
        body: ActionListInstanceProfilesRequest | ActionListInstanceProfilesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the instance profiles that have the specified path prefix. If there are none, the operation returns an
        empty list. For more information about instance profiles, see Using instance profiles in the IAM User Guide. IAM
        resource-listing operations return a subset of the available attributes for the resource. For example, this
        operation does not return tags, even though they are an attribute of the returned object. To view all of the
        information for an instance profile, see GetInstanceProfile. You can paginate the results using the MaxItems and
        Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_instance_profiles(body, request_options=request_options))

    def list_instance_profiles_for_role(
        self,
        body: ActionListInstanceProfilesForRoleRequest | ActionListInstanceProfilesForRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the instance profiles that have the specified associated IAM role. If there are none, the operation
        returns an empty list. For more information about instance profiles, go to Using instance profiles in the IAM
        User Guide. You can paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_instance_profiles_for_role(body, request_options=request_options))

    def tag_instance_profile(
        self,
        body: ActionTagInstanceProfileRequest | ActionTagInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM instance profile. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. Each tag consists of a key name and an associated value. By assigning
        tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to
        resources to aid in organization and search. For example, you could search for all resources with the key name
        Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only an IAM instance profile that has a specified tag attached. For examples of policies that
        show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of
        the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the
        resource is not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide.
        Amazon Web Services always interprets the tag Value as a single string. If you need to store an array, y

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_instance_profile(body, request_options=request_options))

    def untag_instance_profile(
        self,
        body: ActionUntagInstanceProfileRequest | ActionUntagInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the IAM instance profile. For more information about tagging, see Tagging IAM
        resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_instance_profile(body, request_options=request_options))

    @property
    def with_raw_response(self) -> InstanceProfileApiWithRawResponse:
        return self._with_raw_response


class AsyncInstanceProfileApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstanceProfileApiWithRawResponse(client, server, auth)

    async def create_instance_profile(
        self,
        body: ActionCreateInstanceProfileRequest | ActionCreateInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new instance profile. For information about instance profiles, see Using roles for applications on
        Amazon EC2 in the IAM User Guide, and Instance profiles in the Amazon EC2 User Guide. For information about the
        number of instance profiles you can create, see IAM object quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_instance_profile(body, request_options=request_options))

    async def delete_instance_profile(
        self,
        body: ActionDeleteInstanceProfileRequest | ActionDeleteInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified instance profile. The instance profile must not have an associated role. Make sure that
        you do not have any Amazon EC2 instances running with the instance profile you are about to delete. Deleting a
        role or instance profile that is associated with a running instance will break any applications running on the
        instance. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_instance_profile(body, request_options=request_options))

    async def get_instance_profile(
        self,
        body: ActionGetInstanceProfileRequest | ActionGetInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified instance profile, including the instance profile's path, GUID, ARN,
        and role. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_instance_profile(body, request_options=request_options))

    async def list_instance_profiles(
        self,
        body: ActionListInstanceProfilesRequest | ActionListInstanceProfilesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the instance profiles that have the specified path prefix. If there are none, the operation returns an
        empty list. For more information about instance profiles, see Using instance profiles in the IAM User Guide. IAM
        resource-listing operations return a subset of the available attributes for the resource. For example, this
        operation does not return tags, even though they are an attribute of the returned object. To view all of the
        information for an instance profile, see GetInstanceProfile. You can paginate the results using the MaxItems and
        Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_instance_profiles(body, request_options=request_options))

    async def list_instance_profiles_for_role(
        self,
        body: ActionListInstanceProfilesForRoleRequest | ActionListInstanceProfilesForRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the instance profiles that have the specified associated IAM role. If there are none, the operation
        returns an empty list. For more information about instance profiles, go to Using instance profiles in the IAM
        User Guide. You can paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_instance_profiles_for_role(body, request_options=request_options)
        )

    async def tag_instance_profile(
        self,
        body: ActionTagInstanceProfileRequest | ActionTagInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM instance profile. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. Each tag consists of a key name and an associated value. By assigning
        tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to
        resources to aid in organization and search. For example, you could search for all resources with the key name
        Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only an IAM instance profile that has a specified tag attached. For examples of policies that
        show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of
        the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the
        resource is not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide.
        Amazon Web Services always interprets the tag Value as a single string. If you need to store an array, y

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_instance_profile(body, request_options=request_options))

    async def untag_instance_profile(
        self,
        body: ActionUntagInstanceProfileRequest | ActionUntagInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the IAM instance profile. For more information about tagging, see Tagging IAM
        resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_instance_profile(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInstanceProfileApiWithRawResponse:
        return self._with_raw_response


class InstanceProfileApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_instance_profile(
        self,
        body: ActionCreateInstanceProfileRequest | ActionCreateInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceProfileErrorBody]:
        """Creates a new instance profile. For information about instance profiles, see Using roles for applications on
        Amazon EC2 in the IAM User Guide, and Instance profiles in the Amazon EC2 User Guide. For information about the
        number of instance profiles you can create, see IAM object quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateInstanceProfileRequest | ActionCreateInstanceProfileRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_instance_profile_error_mapper,
            request_options=request_options,
        )

    def delete_instance_profile(
        self,
        body: ActionDeleteInstanceProfileRequest | ActionDeleteInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInstanceProfileErrorBody]:
        """Deletes the specified instance profile. The instance profile must not have an associated role. Make sure that
        you do not have any Amazon EC2 instances running with the instance profile you are about to delete. Deleting a
        role or instance profile that is associated with a running instance will break any applications running on the
        instance. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteInstanceProfileRequest | ActionDeleteInstanceProfileRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_instance_profile_error_mapper,
            request_options=request_options,
        )

    def get_instance_profile(
        self,
        body: ActionGetInstanceProfileRequest | ActionGetInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstanceProfileErrorBody]:
        """Retrieves information about the specified instance profile, including the instance profile's path, GUID, ARN,
        and role. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetInstanceProfileRequest | ActionGetInstanceProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instance_profile_error_mapper,
            request_options=request_options,
        )

    def list_instance_profiles(
        self,
        body: ActionListInstanceProfilesRequest | ActionListInstanceProfilesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInstanceProfilesErrorBody]:
        """Lists the instance profiles that have the specified path prefix. If there are none, the operation returns an
        empty list. For more information about instance profiles, see Using instance profiles in the IAM User Guide. IAM
        resource-listing operations return a subset of the available attributes for the resource. For example, this
        operation does not return tags, even though they are an attribute of the returned object. To view all of the
        information for an instance profile, see GetInstanceProfile. You can paginate the results using the MaxItems and
        Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListInstanceProfiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListInstanceProfilesRequest | ActionListInstanceProfilesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_instance_profiles_error_mapper,
            request_options=request_options,
        )

    def list_instance_profiles_for_role(
        self,
        body: ActionListInstanceProfilesForRoleRequest | ActionListInstanceProfilesForRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInstanceProfilesForRoleErrorBody]:
        """Lists the instance profiles that have the specified associated IAM role. If there are none, the operation
        returns an empty list. For more information about instance profiles, go to Using instance profiles in the IAM
        User Guide. You can paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListInstanceProfilesForRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListInstanceProfilesForRoleRequest | ActionListInstanceProfilesForRoleRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_instance_profiles_for_role_error_mapper,
            request_options=request_options,
        )

    def tag_instance_profile(
        self,
        body: ActionTagInstanceProfileRequest | ActionTagInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagInstanceProfileErrorBody]:
        """Adds one or more tags to an IAM instance profile. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. Each tag consists of a key name and an associated value. By assigning
        tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to
        resources to aid in organization and search. For example, you could search for all resources with the key name
        Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only an IAM instance profile that has a specified tag attached. For examples of policies that
        show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of
        the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the
        resource is not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide.
        Amazon Web Services always interprets the tag Value as a single string. If you need to store an array, y

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagInstanceProfileRequest | ActionTagInstanceProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_instance_profile_error_mapper,
            request_options=request_options,
        )

    def untag_instance_profile(
        self,
        body: ActionUntagInstanceProfileRequest | ActionUntagInstanceProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagInstanceProfileErrorBody]:
        """Removes the specified tags from the IAM instance profile. For more information about tagging, see Tagging IAM
        resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUntagInstanceProfileRequest | ActionUntagInstanceProfileRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_instance_profile_error_mapper,
            request_options=request_options,
        )


class AsyncInstanceProfileApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_instance_profile(
        self,
        body: ActionCreateInstanceProfileRequest | ActionCreateInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceProfileErrorBody]:
        """Creates a new instance profile. For information about instance profiles, see Using roles for applications on
        Amazon EC2 in the IAM User Guide, and Instance profiles in the Amazon EC2 User Guide. For information about the
        number of instance profiles you can create, see IAM object quotas in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateInstanceProfileRequest | ActionCreateInstanceProfileRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_instance_profile(
        self,
        body: ActionDeleteInstanceProfileRequest | ActionDeleteInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInstanceProfileErrorBody]:
        """Deletes the specified instance profile. The instance profile must not have an associated role. Make sure that
        you do not have any Amazon EC2 instances running with the instance profile you are about to delete. Deleting a
        role or instance profile that is associated with a running instance will break any applications running on the
        instance. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteInstanceProfileRequest | ActionDeleteInstanceProfileRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def get_instance_profile(
        self,
        body: ActionGetInstanceProfileRequest | ActionGetInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstanceProfileErrorBody]:
        """Retrieves information about the specified instance profile, including the instance profile's path, GUID, ARN,
        and role. For more information about instance profiles, see Using instance profiles in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetInstanceProfileRequest | ActionGetInstanceProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def list_instance_profiles(
        self,
        body: ActionListInstanceProfilesRequest | ActionListInstanceProfilesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInstanceProfilesErrorBody]:
        """Lists the instance profiles that have the specified path prefix. If there are none, the operation returns an
        empty list. For more information about instance profiles, see Using instance profiles in the IAM User Guide. IAM
        resource-listing operations return a subset of the available attributes for the resource. For example, this
        operation does not return tags, even though they are an attribute of the returned object. To view all of the
        information for an instance profile, see GetInstanceProfile. You can paginate the results using the MaxItems and
        Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListInstanceProfiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListInstanceProfilesRequest | ActionListInstanceProfilesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instance_profiles_error_mapper,
            request_options=request_options,
        )

    async def list_instance_profiles_for_role(
        self,
        body: ActionListInstanceProfilesForRoleRequest | ActionListInstanceProfilesForRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInstanceProfilesForRoleErrorBody]:
        """Lists the instance profiles that have the specified associated IAM role. If there are none, the operation
        returns an empty list. For more information about instance profiles, go to Using instance profiles in the IAM
        User Guide. You can paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListInstanceProfilesForRole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListInstanceProfilesForRoleRequest | ActionListInstanceProfilesForRoleRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instance_profiles_for_role_error_mapper,
            request_options=request_options,
        )

    async def tag_instance_profile(
        self,
        body: ActionTagInstanceProfileRequest | ActionTagInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagInstanceProfileErrorBody]:
        """Adds one or more tags to an IAM instance profile. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. Each tag consists of a key name and an associated value. By assigning
        tags to your resources, you can do the following: Administrative grouping and discovery - Attach tags to
        resources to aid in organization and search. For example, you could search for all resources with the key name
        Project and the value MyImportantProject. Or search for all resources with the key name Cost Center and the
        value 41200. Access control - Include tags in IAM user-based and resource-based policies. You can use tags to
        restrict access to only an IAM instance profile that has a specified tag attached. For examples of policies that
        show how to use tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of
        the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the
        resource is not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide.
        Amazon Web Services always interprets the tag Value as a single string. If you need to store an array, y

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagInstanceProfileRequest | ActionTagInstanceProfileRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_instance_profile_error_mapper,
            request_options=request_options,
        )

    async def untag_instance_profile(
        self,
        body: ActionUntagInstanceProfileRequest | ActionUntagInstanceProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagInstanceProfileErrorBody]:
        """Removes the specified tags from the IAM instance profile. For more information about tagging, see Tagging IAM
        resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagInstanceProfile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUntagInstanceProfileRequest | ActionUntagInstanceProfileRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_instance_profile_error_mapper,
            request_options=request_options,
        )
