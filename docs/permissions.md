# Permissions

Each connected tool (an OAuth sign-in or an API key) has its own settings. You choose them on the approval page when a tool signs in, or when you create an API key, and you can change them later with **Edit** in **Settings → Connected AI tools**. Changes apply from the tool's next request, and **Revoke** cuts a tool off straight away. Memories a revoked tool saved stay in your account.

## Defaults for a new connection

| Setting | Default |
|---|---|
| Note access | No notes |
| Include notes shared with me | Off |
| Memory read access | All memories |
| Memory write access | All memories |
| Can dream | Off |
| Note write access | Read only |
| Can delete notes | Off |

## Note access

| Choice | What the tool can read |
|---|---|
| No notes | Nothing. `note_get` isn't offered and search returns memories only. |
| Only notes under these tags | A note whose tags include **any** tag you picked, or a tag under one. Untagged notes are left out. |
| All notes | Every note you own, untagged ones included. |

Granting a tag covers everything under it, including sub-tags you create later: `#work` covers `#work#clients#acme`. It never matches a different tag that merely starts the same way: `#work` doesn't cover `#workshop`.

Note access is always read-only. Tools can't create, change or delete notes.

## Include notes shared with me

Off by default, so a tool only sees notes you own. When on, it also covers notes that reach you through sharing: notes shared with you directly, shares you accepted and tags shared with you. With "Only notes under these tags", a shared note still has to carry one of the granted tags itself. The box only applies when note access isn't "No notes".

## Note write access and Can delete notes

**Read only** by default. **Write notes under these tags** or **Write every note it can read** lets the tool create, add to, edit and retag notes (`note_create`, `note_append`, `note_update`). A tool only writes notes it can also read under note access; with tags, a note needs one of them, as for reading.

- Before a tool changes a note, Postaira keeps the user's text as a version, and the tool's change is a version of its own, named after the tool, so both show in the note's History.
- While the user has a note open in Postaira, writes to it are refused with `note_open`.
- With "Include notes shared with me", a tool can add to or edit a shared note only if the share lets the user edit it. It can't retag or delete someone else's note.
- **Can delete notes** (off by default) adds `note_delete`. Deleting removes the note, its files and its History, and can't be undone in Postaira.

## Memory read access and memory write access

Each is **All memories** or **Only memories under these tags**.

- With tags, a tool can read a memory only if **every** one of its tags is inside the tags you picked. This is stricter than the rule for notes, so a tool limited to `#agents#cursor` can't read a memory that's also tagged `#finance`.
- Untagged memories need "All memories".
- To save, change or delete a memory, all its tags (and all the new tags, when retagging) must be inside **both** read and write access.

## Can dream

Gives the tool the dream tools and the `dream` prompt, so it can merge and rewrite memories. Dream changes still follow memory access. See [dreaming.md](dreaming.md).

## Use my notes for meaning search

One account-wide switch under **Settings → Connected AI tools → Meaning search**, off by default.

Search always matches keywords. For meaning search, Postaira sends text to OpenAI to build an index:

- Memory text is indexed when a memory is saved or changed.
- Note text is only sent if you turn this switch on. Turning it off deletes your notes' index.

If meaning search isn't available, search falls back to keywords and reports `searchMode: "keyword"`.

## Example

Cursor has note access "Only notes under these tags" with `#work`, memory read access `#work` and `#agents`, and memory write access `#agents#cursor`.

| Item and its tags | Read? | Change? |
|---|---|---|
| Note `#work#clients#acme` | Yes | No (notes are read-only) |
| Note `#workshop` | No | No |
| Note `#recipes` + `#work` | Yes (one matching tag is enough for notes) | No |
| Untagged note | No | No |
| Memory `#agents#cursor#setup` | Yes | Yes |
| Memory `#work#clients` | Yes | No (outside write access) |
| Memory `#agents` + `#finance` | No (every tag must be inside) | No |
| Untagged memory | No | No |

Tags are case-sensitive: `#Work` and `#work` are different.

## Credentials

- API keys start with `pa_live_` and are shown once. Postaira stores only a SHA-256 hash and the last four characters.
- OAuth access tokens last one hour; refresh tokens are replaced on each use.
- Your Postaira login token isn't accepted on the AI tool addresses, and AI tool credentials can't log in to Postaira.
