<!-- Generated file — do not edit; regenerated with the SDK. -->

# Message — operations

Accessor: `client.message` · Source: `act_on/apis/message.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.message.add_new_template_or_draft_message

- **Route**: `POST /api/1/message`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_new_template_or_draft_message(*, body: Api1MessageRequest | Api1MessageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1MessageRequest` | `act_on/models/api1_message_request.py` |
| `Api1MessageRequestDict` | `act_on/models/api1_message_request.py` |

### client.message.delete_a_message

- **Route**: `DELETE /api/1/message/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_a_message(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.message.get_message_html_contents

- **Route**: `GET /api/1/message/{id}/{recid}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_message_html_contents(id_: str, recid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `recid`
- **Params**: `id_` — path `id` · `recid` — path
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.message.get_message_list

- **Route**: `GET /api/1/message?`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_message_list(*, type_: str | None = None, count: str | None = None, offset: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `type_` — query `type` · `count` — query · `offset` — query
- **Returns (parsed)**: `Api1MessageResponse`
- **Returns (raw)**: `ApiResult[Api1MessageResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1MessageResponse` | `act_on/models/api1_message_response.py` |

### client.message.get_message_report

- **Route**: `GET /api/1/message/{id}/report`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_message_report(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1MessageReportResponse`
- **Returns (raw)**: `ApiResult[Api1MessageReportResponse, GetMessageReportErrorBody]`
- **Error**: `GetMessageReportErrorBody` — **Case A (typed)**
- **Error arms**: `Api1MessageReport400Error1` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MessageReportResponse` | `act_on/models/api1_message_report_response.py` |
| `GetMessageReportErrorBody` | `act_on/errors/get_message_report_error.py` |
| `Api1MessageReport400Error1` | `act_on/models/api1_message_report400_error1.py` |

### client.message.get_message_report_by_time_period

- **Route**: `GET /api/1/message/report`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_message_report_by_time_period(*, period: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `period` — query
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, GetMessageReportByTimePeriodErrorBody]`
- **Error**: `GetMessageReportByTimePeriodErrorBody` — **Case A (typed)**
- **Error arms**: `Api1MessageReport400Error1` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMessageReportByTimePeriodErrorBody` | `act_on/errors/get_message_report_by_time_period_error.py` |
| `Api1MessageReport400Error1` | `act_on/models/api1_message_report400_error1.py` |

### client.message.get_message_report_drilldown

- **Route**: `GET /api/1/message/{id}/report/{drilldown}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_message_report_drilldown(id_: str, drilldown: str, *, count: str | None = None, offset: str | None = None, responseformat: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `drilldown`
- **Params**: `id_` — path `id` · `drilldown` — path · `count` — query · `offset` — query · `responseformat` — query
- **Returns (parsed)**: `Api1MessageReportResponse1`
- **Returns (raw)**: `ApiResult[Api1MessageReportResponse1, GetMessageReportDrilldownErrorBody]`
- **Error**: `GetMessageReportDrilldownErrorBody` — **Case A (typed)**
- **Error arms**: `Api1MessageReport400Error1` [400] · `Api1MessageReport404Error1` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MessageReportResponse1` | `act_on/models/api1_message_report_response1.py` |
| `GetMessageReportDrilldownErrorBody` | `act_on/errors/get_message_report_drilldown_error.py` |
| `Api1MessageReport400Error1` | `act_on/models/api1_message_report400_error1.py` |
| `Api1MessageReport404Error1` | `act_on/models/api1_message_report404_error1.py` |

### client.message.resend_a_message

- **Route**: `PUT /api/1/message/{msgid}/send`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def resend_a_message(msgid: str, *, body: Api1MessageSendRequest1 | Api1MessageSendRequest1Dict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `msgid`
- **Params**: `msgid` — path · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1MessageSendRequest1` | `act_on/models/api1_message_send_request1.py` |
| `Api1MessageSendRequest1Dict` | `act_on/models/api1_message_send_request1.py` |

### client.message.send_a_message

- **Route**: `POST /api/1/message/{msgid}/send`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def send_a_message(msgid: str, *, body: Api1MessageSendRequest | Api1MessageSendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `msgid`
- **Params**: `msgid` — path · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, SendAMessageErrorBody]`
- **Error**: `SendAMessageErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MessageSendRequest` | `act_on/models/api1_message_send_request.py` |
| `Api1MessageSendRequestDict` | `act_on/models/api1_message_send_request.py` |
| `SendAMessageErrorBody` | `act_on/errors/send_a_message_error.py` |

### client.message.update_template_or_draft_message

- **Route**: `PUT /api/1/message/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_template_or_draft_message(id_: str, *, body: Api1MessageRequest1 | Api1MessageRequest1Dict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1MessageRequest1` | `act_on/models/api1_message_request1.py` |
| `Api1MessageRequest1Dict` | `act_on/models/api1_message_request1.py` |

