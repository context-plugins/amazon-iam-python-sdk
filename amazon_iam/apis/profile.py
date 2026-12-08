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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_profile2_error import CreateProfile2ErrorBody, create_profile2_error_mapper
from ..errors.delete_profile_error import DeleteProfileErrorBody, delete_profile_error_mapper
from ..errors.get_profile_error import GetProfileErrorBody, get_profile_error_mapper
from ..errors.list_profiles2_error import ListProfiles2ErrorBody, list_profiles2_error_mapper
from ..errors.update_profile_error import UpdateProfileErrorBody, update_profile_error_mapper
from ..models.list_profiles_response import ListProfilesResponse
from ..models.profile_detail_response import ProfileDetailResponse
from ..models.profile_request import ProfileRequest, ProfileRequestDict
from ..models.profiles_request import ProfilesRequest, ProfilesRequestDict
from ..server.server import Server


class Profile:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProfileWithRawResponse(client, server, auth)

    def create_profile2(
        self,
        *,
        body: ProfilesRequest | ProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileDetailResponse:
        """Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to
        intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_profile2(body=body, request_options=request_options))

    def delete_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileDetailResponse:
        """Deletes a profile. Required permissions: rolesanywhere:DeleteProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_profile(profile_id, request_options=request_options))

    def get_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileDetailResponse:
        """Gets a profile. Required permissions: rolesanywhere:GetProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_profile(profile_id, request_options=request_options))

    def list_profiles2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProfilesResponse:
        """Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListProfiles.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_profiles2(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    def update_profile(
        self,
        profile_id: str,
        *,
        body: ProfileRequest | ProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileDetailResponse:
        """Updates a profile, a list of the roles that IAM Roles Anywhere service is trusted to assume. You use profiles
        to intersect permissions with IAM managed policies. Required permissions: rolesanywhere:UpdateProfile.

        Args:
            profile_id: The unique identifier of the profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.update_profile(profile_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ProfileWithRawResponse:
        return self._with_raw_response


class AsyncProfile:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProfileWithRawResponse(client, server, auth)

    async def create_profile2(
        self,
        *,
        body: ProfilesRequest | ProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileDetailResponse:
        """Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to
        intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_profile2(body=body, request_options=request_options))

    async def delete_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileDetailResponse:
        """Deletes a profile. Required permissions: rolesanywhere:DeleteProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_profile(profile_id, request_options=request_options))

    async def get_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileDetailResponse:
        """Gets a profile. Required permissions: rolesanywhere:GetProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_profile(profile_id, request_options=request_options))

    async def list_profiles2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProfilesResponse:
        """Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListProfiles.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_profiles2(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    async def update_profile(
        self,
        profile_id: str,
        *,
        body: ProfileRequest | ProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileDetailResponse:
        """Updates a profile, a list of the roles that IAM Roles Anywhere service is trusted to assume. You use profiles
        to intersect permissions with IAM managed policies. Required permissions: rolesanywhere:UpdateProfile.

        Args:
            profile_id: The unique identifier of the profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_profile(profile_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncProfileWithRawResponse:
        return self._with_raw_response


class ProfileWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_profile2(
        self,
        *,
        body: ProfilesRequest | ProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDetailResponse, CreateProfile2ErrorBody]:
        """Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to
        intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilesRequest | ProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileDetailResponse],
            error_mapper=create_profile2_error_mapper,
            request_options=request_options,
        )

    def delete_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDetailResponse, DeleteProfileErrorBody]:
        """Deletes a profile. Required permissions: rolesanywhere:DeleteProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profile/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileDetailResponse],
            error_mapper=delete_profile_error_mapper,
            request_options=request_options,
        )

    def get_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDetailResponse, GetProfileErrorBody]:
        """Gets a profile. Required permissions: rolesanywhere:GetProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profile/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileDetailResponse],
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )

    def list_profiles2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfilesResponse, ListProfiles2ErrorBody]:
        """Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListProfiles.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profiles"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProfilesResponse],
            error_mapper=list_profiles2_error_mapper,
            request_options=request_options,
        )

    def update_profile(
        self,
        profile_id: str,
        *,
        body: ProfileRequest | ProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDetailResponse, UpdateProfileErrorBody]:
        """Updates a profile, a list of the roles that IAM Roles Anywhere service is trusted to assume. You use profiles
        to intersect permissions with IAM managed policies. Required permissions: rolesanywhere:UpdateProfile.

        Args:
            profile_id: The unique identifier of the profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profile/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfileRequest | ProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileDetailResponse],
            error_mapper=update_profile_error_mapper,
            request_options=request_options,
        )


class AsyncProfileWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_profile2(
        self,
        *,
        body: ProfilesRequest | ProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDetailResponse, CreateProfile2ErrorBody]:
        """Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to
        intersect permissions with IAM managed policies. Required permissions: rolesanywhere:CreateProfile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilesRequest | ProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileDetailResponse],
            error_mapper=create_profile2_error_mapper,
            request_options=request_options,
        )

    async def delete_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDetailResponse, DeleteProfileErrorBody]:
        """Deletes a profile. Required permissions: rolesanywhere:DeleteProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profile/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileDetailResponse],
            error_mapper=delete_profile_error_mapper,
            request_options=request_options,
        )

    async def get_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDetailResponse, GetProfileErrorBody]:
        """Gets a profile. Required permissions: rolesanywhere:GetProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profile/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileDetailResponse],
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )

    async def list_profiles2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfilesResponse, ListProfiles2ErrorBody]:
        """Lists all profiles in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListProfiles.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profiles"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProfilesResponse],
            error_mapper=list_profiles2_error_mapper,
            request_options=request_options,
        )

    async def update_profile(
        self,
        profile_id: str,
        *,
        body: ProfileRequest | ProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDetailResponse, UpdateProfileErrorBody]:
        """Updates a profile, a list of the roles that IAM Roles Anywhere service is trusted to assume. You use profiles
        to intersect permissions with IAM managed policies. Required permissions: rolesanywhere:UpdateProfile.

        Args:
            profile_id: The unique identifier of the profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profile/{profileId}"),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfileRequest | ProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileDetailResponse],
            error_mapper=update_profile_error_mapper,
            request_options=request_options,
        )
