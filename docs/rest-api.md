# REST API

Base URL: `https://member.postaira.com/api/agent/v1`

Every request needs an API key from **Settings → Connected AI tools → Create API key** in Postaira:

```
Authorization: Bearer PASTE_YOUR_KEY_HERE
```

Send JSON bodies with `Content-Type: application/json`. Responses are JSON. Memories use the [memory object](tools.md#the-memory-object). The API follows the same access rules as the MCP tools: see [permissions.md](permissions.md).

The examples read the key from an environment variable:

```sh
export POSTAIRA_API_KEY=PASTE_YOUR_KEY_HERE
```

Tags start with `#`, which must be sent as `%23` in a URL. The examples use `curl -G --data-urlencode` so curl encodes them for you.

## Start

### GET /start

What a tool needs at the start of a conversation: `{ instructions, counts, tags, core }`, the same as the MCP tool `memory_start`.

## Memories

### POST /memories

Save a memory. Body: `content` (required), `tags`, `stage` (`"short"`, the default, or `"long"`), `linkedNote`, `allowDuplicate`. Returns **201** and the memory, or **409** `likely_duplicate` when a memory this key can read has the same text or the same meaning (see [tools.md](tools.md#memory_save)).

```sh
curl -sS https://member.postaira.com/api/agent/v1/memories \
  -H "Authorization: Bearer $POSTAIRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"content": "Prefers status updates as three bullet points.", "tags": ["#work#updates"], "stage": "long"}'
```

### GET /memories

List memories this key can read, most recently updated first.

| Query | Notes |
|---|---|
| `tags` | Comma-separated (or repeated). Only memories with a tag under each one. |
| `stage` | `short` or `long`. |
| `limit` | 1-100, default 50. |
| `cursor` | The `nextCursor` from the previous page. |
| `includeArchived` | `true` or `false` (default `false`). |

Returns `{ items, nextCursor }`. `nextCursor` is `null` on the last page.

```sh
curl -sS -G https://member.postaira.com/api/agent/v1/memories \
  -H "Authorization: Bearer $POSTAIRA_API_KEY" \
  --data-urlencode "tags=#work" \
  --data-urlencode "stage=long" \
  --data-urlencode "limit=20"
```

### GET /memories/{id}

Returns the memory.

```sh
curl -sS https://member.postaira.com/api/agent/v1/memories/PASTE_MEMORY_ID_HERE \
  -H "Authorization: Bearer $POSTAIRA_API_KEY"
```

### PATCH /memories/{id}

Body: `baseVersion` (required, the version you last read) and any of `content`, `tags` (replaces all tags), `stage`. Returns the updated memory. If the memory changed since `baseVersion`, you get **409** `version_conflict` with the current memory in `current`.

```sh
curl -sS -X PATCH https://member.postaira.com/api/agent/v1/memories/PASTE_MEMORY_ID_HERE \
  -H "Authorization: Bearer $POSTAIRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"baseVersion": 1, "content": "Prefers status updates as three bullet points, sent on Fridays."}'
```

### DELETE /memories/{id}

Returns `{ id, deletedAt }`. The account owner can restore it in the Postaira app.

```sh
curl -sS -X DELETE https://member.postaira.com/api/agent/v1/memories/PASTE_MEMORY_ID_HERE \
  -H "Authorization: Bearer $POSTAIRA_API_KEY"
```

## Search

### GET /search

| Query | Notes |
|---|---|
| `q` | Required. |
| `tags` | Only results under every one of these tags. |
| `limit` | 1-50, default 10. |
| `include` | `memories`, `notes` or `memories,notes` (default both). Notes need note access. |

Returns `{ searchMode, results }`. `searchMode` is `hybrid` or `keyword`. Each result has `type`, `id`, `tags`, `snippet`, `updatedAt` and `score`.

```sh
curl -sS -G https://member.postaira.com/api/agent/v1/search \
  -H "Authorization: Bearer $POSTAIRA_API_KEY" \
  --data-urlencode "q=how do I like status updates" \
  --data-urlencode "tags=#work" \
  --data-urlencode "limit=5"
```

## Tags

### GET /tags

Returns `{ tags }`: every tag on the memories this key can read, sorted.

```sh
curl -sS https://member.postaira.com/api/agent/v1/tags \
  -H "Authorization: Bearer $POSTAIRA_API_KEY"
```

## Notes

### GET /notes/{id}

Needs note access. Returns `{ id, title, tags, text, updatedAt, version }`. A note the key can't see returns 404, like one that doesn't exist.

```sh
curl -sS https://member.postaira.com/api/agent/v1/notes/PASTE_NOTE_ID_HERE \
  -H "Authorization: Bearer $POSTAIRA_API_KEY"
```

### POST /notes

Needs note write access. Body: `title`, `content`, `tags` (see [tools.md](tools.md#note_create)). Returns **201** and the note.

### POST /notes/{id}/append

Body: `content` (required), `baseVersion` (optional). Returns the note.

### PATCH /notes/{id}

Body: `baseVersion` (required) and any of `content` (replaces all the text) and `tags` (replaces the tags). Returns the note, or **409** `version_conflict` with `current`.

### DELETE /notes/{id}

Needs **Can delete notes**. Returns `{ id, deleted: true }`.

Note writes return **409** `note_open` while the user has the note open in Postaira, **403** `note_write_not_allowed` / `note_delete_not_allowed` without the permission, and **403** `out_of_scope` outside write access.

## Dreaming

These need **Can dream** on the key. See [dreaming.md](dreaming.md).

| Route | Body | Returns |
|---|---|---|
| `POST /dream/start` | `tags`, `limit` (1-100, default 50) | `{ runId, groups }` |
| `POST /dream/merge` | `runId`, `sources` (1-50 ids), `content`, `tags` | 201 and the new long-term memory |
| `POST /dream/update` | `runId`, `longId`, `baseVersion`, `content`, `sources` | The updated memory |
| `POST /dream/flag` | `runId`, `longId`, `shortId`, `reason` (up to 500 characters) | `{ flagged: true }` |
| `POST /dream/finish` | `runId` | `{ id, connectionId, startedAt, finishedAt, autoClosed, merged, updated, flagged }` |

```sh
curl -sS -X POST https://member.postaira.com/api/agent/v1/dream/start \
  -H "Authorization: Bearer $POSTAIRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"limit": 20}'

curl -sS -X POST https://member.postaira.com/api/agent/v1/dream/finish \
  -H "Authorization: Bearer $POSTAIRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"runId": "PASTE_RUN_ID_HERE"}'
```

## Errors

Errors look like `{ "error": "<code>", "message": "..." }`, sometimes with extra fields.

| Status | Code | Meaning |
|---|---|---|
| 400 | `invalid_input`, `invalid_tag`, `base_version_required` | A field is missing or malformed. The message says which. |
| 401 | `unauthorized` | Missing, unknown or revoked key. Includes a `WWW-Authenticate` header for MCP clients. A Postaira login token doesn't work here. |
| 402 | `plan_limit` | The plan's memory limit is reached. Includes `limit` and `plan`. |
| 403 | `out_of_scope` | The memory's tags, or the new tags, are outside this key's write access. |
| 403 | `dream_not_allowed` | The key doesn't have Can dream. |
| 404 | `not_found` | No such memory, note or run, or this key can't see it. |
| 409 | `version_conflict` | The memory changed since your `baseVersion`. `current` holds it as it is now. |
| 409 | `likely_duplicate` | A memory this key can read already says the same thing. `existing` holds it and `similarity` how close it is (1 for identical text). Update it, or resend with `allowDuplicate: true`. |
| 409 | `note_open` | The user has this note open in Postaira. Try again later; nothing was changed. |
| 403 | `note_write_not_allowed` | This key can't write notes. |
| 403 | `note_delete_not_allowed` | This key can't delete notes. |
| 409 | `dream_in_progress` | This key already has an open dream run. Finish it, or wait: runs close themselves after an hour. |
| 409 | `dream_closed` | The run is already finished. |
| 409 | `invalid_source` | A source isn't a short-term memory that's still unconsolidated and unarchived. |
| 409 | `dream_undone` | The owner undid this merge in the app while it was running. Nothing was kept. |
| 413 | `memory_too_large` | The text is over 16,384 bytes after HTML is stripped. |
| 429 | `rate_limited` | Too many requests this minute. Wait for the seconds in the `Retry-After` header (also in `retryAfter`). |
| 500 | `server_error` | Something went wrong on Postaira's side. Try again shortly. |

## Limits

| Plan | Memories kept, today | Connected tools | Requests per minute, per key |
|---|---|---|---|
| Free | 10,000 | 3 | 60 |
| Basic | 50,000 | 10 | 120 |
| Pro | 50,000 (250,000 planned) | 25 | 300 |
| Premium | 50,000 (1,000,000 planned) | Unlimited | 600 |

In this first release every plan holds at most 50,000 memories. Archived memories count toward the limit and deleted ones don't. At a limit, reads, searches, edits and deletes keep working; only new memories are refused.
