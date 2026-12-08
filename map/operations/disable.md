<!-- Generated file — do not edit; regenerated with the SDK. -->

# Disable — operations

Accessor: `client.disable` · Source: `amazon_iam/apis/disable.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.disable.disable_crl

- **Route**: `POST /crl/{crlId}/disable`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def disable_crl(crl_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `crl_id`
- **Params**: `crl_id` — path `crlId`
- **Returns (parsed)**: `CrlDetailResponse`
- **Returns (raw)**: `ApiResult[CrlDetailResponse, DisableCrlErrorBody]`
- **Error**: `DisableCrlErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrlDetailResponse` | `amazon_iam/models/crl_detail_response.py` |
| `DisableCrlErrorBody` | `amazon_iam/errors/disable_crl_error.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.disable.disable_profile

- **Route**: `POST /profile/{profileId}/disable`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def disable_profile(profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path `profileId`
- **Returns (parsed)**: `ProfileDetailResponse`
- **Returns (raw)**: `ApiResult[ProfileDetailResponse, DisableProfileErrorBody]`
- **Error**: `DisableProfileErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileDetailResponse` | `amazon_iam/models/profile_detail_response.py` |
| `DisableProfileErrorBody` | `amazon_iam/errors/disable_profile_error.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.disable.disable_trust_anchor

- **Route**: `POST /trustanchor/{trustAnchorId}/disable`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def disable_trust_anchor(trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `trust_anchor_id`
- **Params**: `trust_anchor_id` — path `trustAnchorId`
- **Returns (parsed)**: `TrustAnchorDetailResponse`
- **Returns (raw)**: `ApiResult[TrustAnchorDetailResponse, DisableTrustAnchorErrorBody]`
- **Error**: `DisableTrustAnchorErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrustAnchorDetailResponse` | `amazon_iam/models/trust_anchor_detail_response.py` |
| `DisableTrustAnchorErrorBody` | `amazon_iam/errors/disable_trust_anchor_error.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

