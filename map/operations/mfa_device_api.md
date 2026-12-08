<!-- Generated file — do not edit; regenerated with the SDK. -->

# MfaDeviceApi — operations

Accessor: `client.mfa_device_api` · Source: `amazon_iam/apis/mfa_device_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mfa_device_api.enable_mfa_device

- **Route**: `POST /?Action=EnableMFADevice`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_mfa_device(body: ActionEnableMfaDeviceRequest | ActionEnableMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableMfaDeviceErrorBody]`
- **Error**: `EnableMfaDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionEnableMfaDeviceRequest` | `amazon_iam/models/action_enable_mfa_device_request.py` |
| `ActionEnableMfaDeviceRequestDict` | `amazon_iam/models/action_enable_mfa_device_request.py` |
| `EnableMfaDeviceErrorBody` | `amazon_iam/errors/enable_mfa_device_error.py` |

### client.mfa_device_api.get_mfa_device

- **Route**: `POST /?Action=GetMFADevice`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_mfa_device(body: ActionGetMfaDeviceRequest | ActionGetMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetMfaDeviceErrorBody]`
- **Error**: `GetMfaDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetMfaDeviceRequest` | `amazon_iam/models/action_get_mfa_device_request.py` |
| `ActionGetMfaDeviceRequestDict` | `amazon_iam/models/action_get_mfa_device_request.py` |
| `GetMfaDeviceErrorBody` | `amazon_iam/errors/get_mfa_device_error.py` |

### client.mfa_device_api.list_mfa_devices

- **Route**: `POST /?Action=ListMFADevices`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_mfa_devices(body: ActionListMfaDevicesRequest | ActionListMfaDevicesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListMfaDevicesErrorBody]`
- **Error**: `ListMfaDevicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListMfaDevicesRequest` | `amazon_iam/models/action_list_mfa_devices_request.py` |
| `ActionListMfaDevicesRequestDict` | `amazon_iam/models/action_list_mfa_devices_request.py` |
| `ListMfaDevicesErrorBody` | `amazon_iam/errors/list_mfa_devices_error.py` |

### client.mfa_device_api.tag_mfa_device

- **Route**: `POST /?Action=TagMFADevice`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_mfa_device(body: ActionTagMfaDeviceRequest | ActionTagMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagMfaDeviceErrorBody]`
- **Error**: `TagMfaDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTagMfaDeviceRequest` | `amazon_iam/models/action_tag_mfa_device_request.py` |
| `ActionTagMfaDeviceRequestDict` | `amazon_iam/models/action_tag_mfa_device_request.py` |
| `TagMfaDeviceErrorBody` | `amazon_iam/errors/tag_mfa_device_error.py` |

### client.mfa_device_api.untag_mfa_device

- **Route**: `POST /?Action=UntagMFADevice`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_mfa_device(body: ActionUntagMfaDeviceRequest | ActionUntagMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagMfaDeviceErrorBody]`
- **Error**: `UntagMfaDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUntagMfaDeviceRequest` | `amazon_iam/models/action_untag_mfa_device_request.py` |
| `ActionUntagMfaDeviceRequestDict` | `amazon_iam/models/action_untag_mfa_device_request.py` |
| `UntagMfaDeviceErrorBody` | `amazon_iam/errors/untag_mfa_device_error.py` |

