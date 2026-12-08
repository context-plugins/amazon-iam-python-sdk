<!-- Generated file — do not edit; regenerated with the SDK. -->

# PolicyVersionApi — operations

Accessor: `client.policy_version_api` · Source: `amazon_iam/apis/policy_version_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy_version_api.create_policy_version

- **Route**: `POST /?Action=CreatePolicyVersion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_policy_version(body: ActionCreatePolicyVersionRequest | ActionCreatePolicyVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePolicyVersionErrorBody]`
- **Error**: `CreatePolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreatePolicyVersionRequest` | `amazon_iam/models/action_create_policy_version_request.py` |
| `ActionCreatePolicyVersionRequestDict` | `amazon_iam/models/action_create_policy_version_request.py` |
| `CreatePolicyVersionErrorBody` | `amazon_iam/errors/create_policy_version_error.py` |

### client.policy_version_api.delete_policy_version

- **Route**: `POST /?Action=DeletePolicyVersion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_policy_version(body: ActionDeletePolicyVersionRequest | ActionDeletePolicyVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePolicyVersionErrorBody]`
- **Error**: `DeletePolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeletePolicyVersionRequest` | `amazon_iam/models/action_delete_policy_version_request.py` |
| `ActionDeletePolicyVersionRequestDict` | `amazon_iam/models/action_delete_policy_version_request.py` |
| `DeletePolicyVersionErrorBody` | `amazon_iam/errors/delete_policy_version_error.py` |

### client.policy_version_api.get_policy_version

- **Route**: `POST /?Action=GetPolicyVersion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_policy_version(body: ActionGetPolicyVersionRequest | ActionGetPolicyVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPolicyVersionErrorBody]`
- **Error**: `GetPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetPolicyVersionRequest` | `amazon_iam/models/action_get_policy_version_request.py` |
| `ActionGetPolicyVersionRequestDict` | `amazon_iam/models/action_get_policy_version_request.py` |
| `GetPolicyVersionErrorBody` | `amazon_iam/errors/get_policy_version_error.py` |

### client.policy_version_api.list_policy_versions

- **Route**: `POST /?Action=ListPolicyVersions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_policy_versions(body: ActionListPolicyVersionsRequest | ActionListPolicyVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPolicyVersionsErrorBody]`
- **Error**: `ListPolicyVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListPolicyVersionsRequest` | `amazon_iam/models/action_list_policy_versions_request.py` |
| `ActionListPolicyVersionsRequestDict` | `amazon_iam/models/action_list_policy_versions_request.py` |
| `ListPolicyVersionsErrorBody` | `amazon_iam/errors/list_policy_versions_error.py` |

