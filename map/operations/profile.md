<!-- Generated file — do not edit; regenerated with the SDK. -->

# Profile — operations

Accessor: `client.profile` · Source: `amazon_iam/apis/profile.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.profile.create_profile2

- **Route**: `POST /profiles`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def create_profile2(*, body: ProfilesRequest | ProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ProfileDetailResponse`
- **Returns (raw)**: `ApiResult[ProfileDetailResponse, CreateProfile2ErrorBody]`
- **Error**: `CreateProfile2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilesRequest` | `amazon_iam/models/profiles_request.py` |
| `ProfilesRequestDict` | `amazon_iam/models/profiles_request.py` |
| `ProfileDetailResponse` | `amazon_iam/models/profile_detail_response.py` |
| `CreateProfile2ErrorBody` | `amazon_iam/errors/create_profile2_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.profile.delete_profile

- **Route**: `DELETE /profile/{profileId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def delete_profile(profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path `profileId`
- **Returns (parsed)**: `ProfileDetailResponse`
- **Returns (raw)**: `ApiResult[ProfileDetailResponse, DeleteProfileErrorBody]`
- **Error**: `DeleteProfileErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileDetailResponse` | `amazon_iam/models/profile_detail_response.py` |
| `DeleteProfileErrorBody` | `amazon_iam/errors/delete_profile_error.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.profile.get_profile

- **Route**: `GET /profile/{profileId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def get_profile(profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path `profileId`
- **Returns (parsed)**: `ProfileDetailResponse`
- **Returns (raw)**: `ApiResult[ProfileDetailResponse, GetProfileErrorBody]`
- **Error**: `GetProfileErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileDetailResponse` | `amazon_iam/models/profile_detail_response.py` |
| `GetProfileErrorBody` | `amazon_iam/errors/get_profile_error.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.profile.list_profiles2

- **Route**: `GET /profiles`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def list_profiles2(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `page_size` — query `pageSize`
- **Returns (parsed)**: `ListProfilesResponse`
- **Returns (raw)**: `ApiResult[ListProfilesResponse, ListProfiles2ErrorBody]`
- **Error**: `ListProfiles2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProfilesResponse` | `amazon_iam/models/list_profiles_response.py` |
| `ListProfiles2ErrorBody` | `amazon_iam/errors/list_profiles2_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.profile.update_profile

- **Route**: `PATCH /profile/{profileId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def update_profile(profile_id: str, *, body: ProfileRequest | ProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path `profileId` · `body` — JSON body
- **Returns (parsed)**: `ProfileDetailResponse`
- **Returns (raw)**: `ApiResult[ProfileDetailResponse, UpdateProfileErrorBody]`
- **Error**: `UpdateProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileRequest` | `amazon_iam/models/profile_request.py` |
| `ProfileRequestDict` | `amazon_iam/models/profile_request.py` |
| `ProfileDetailResponse` | `amazon_iam/models/profile_detail_response.py` |
| `UpdateProfileErrorBody` | `amazon_iam/errors/update_profile_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

