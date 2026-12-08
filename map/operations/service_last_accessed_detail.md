<!-- Generated file — do not edit; regenerated with the SDK. -->

# ServiceLastAccessedDetail — operations

Accessor: `client.service_last_accessed_detail` · Source: `amazon_iam/apis/service_last_accessed_detail.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.service_last_accessed_detail.generate_service_last_accessed_details

- **Route**: `POST /?Action=GenerateServiceLastAccessedDetails`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def generate_service_last_accessed_details(body: ActionGenerateServiceLastAccessedDetailsRequest | ActionGenerateServiceLastAccessedDetailsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateServiceLastAccessedDetailsErrorBody]`
- **Error**: `GenerateServiceLastAccessedDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGenerateServiceLastAccessedDetailsRequest` | `amazon_iam/models/action_generate_service_last_accessed_details_request.py` |
| `ActionGenerateServiceLastAccessedDetailsRequestDict` | `amazon_iam/models/action_generate_service_last_accessed_details_request.py` |
| `GenerateServiceLastAccessedDetailsErrorBody` | `amazon_iam/errors/generate_service_last_accessed_details_error.py` |

### client.service_last_accessed_detail.get_service_last_accessed_details

- **Route**: `POST /?Action=GetServiceLastAccessedDetails`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_service_last_accessed_details(body: ActionGetServiceLastAccessedDetailsRequest | ActionGetServiceLastAccessedDetailsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetServiceLastAccessedDetailsErrorBody]`
- **Error**: `GetServiceLastAccessedDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetServiceLastAccessedDetailsRequest` | `amazon_iam/models/action_get_service_last_accessed_details_request.py` |
| `ActionGetServiceLastAccessedDetailsRequestDict` | `amazon_iam/models/action_get_service_last_accessed_details_request.py` |
| `GetServiceLastAccessedDetailsErrorBody` | `amazon_iam/errors/get_service_last_accessed_details_error.py` |

### client.service_last_accessed_detail.get_service_last_accessed_details_with_entities

- **Route**: `POST /?Action=GetServiceLastAccessedDetailsWithEntities`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_service_last_accessed_details_with_entities(body: ActionGetServiceLastAccessedDetailsWithEntitiesRequest | ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetServiceLastAccessedDetailsWithEntitiesErrorBody]`
- **Error**: `GetServiceLastAccessedDetailsWithEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetServiceLastAccessedDetailsWithEntitiesRequest` | `amazon_iam/models/action_get_service_last_accessed_details_with_entities_request.py` |
| `ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict` | `amazon_iam/models/action_get_service_last_accessed_details_with_entities_request.py` |
| `GetServiceLastAccessedDetailsWithEntitiesErrorBody` | `amazon_iam/errors/get_service_last_accessed_details_with_entities_error.py` |

