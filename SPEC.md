# VoltDocs Repository Specification

Version: **1** (`schemaVersion: 1`)

This document specifies how to structure a repository of components so it can be
consumed by the VoltDocs documentation software.

---

## 1. Git repository layout

```
<repo-root>/
├── voltdocs.config.yaml            # repository manifest (required)
└── entries/                        # entriesDir from the config
    ├── passives/
    │   └── resistors/
    │       ├── _folder.yaml         # optional folder-level defaults
    │       └── rc0402-10k/          # ← an ENTRY (folder name is a slug, not the id)
    │           ├── entry.yaml       # entry manifest (required — the marker file)
    │           ├── index.md         # documentation body
    │           ├── assets/          # in-repo binaries (datasheets, images…)
    │           │   └── datasheet.pdf
    │           └── revisions/        # optional historical revisions
    │               └── 1.0.0/
    │                   ├── entry.yaml
    │                   └── index.md
    └── connectors/
        └── usb-c-16pin/
            ├── entry.yaml
            └── index.md
```

Folders are **organisational only**. They group entries for humans and provide
inheritable defaults; they carry no identity.

### 1.1 Repository manifest — `voltdocs.config.yaml`

```yaml
schemaVersion: 1
name: Example Component Library
entriesDir: entries
# Optional — see §1.7. The first locale (or `defaultLocale`) is the language
# the plain files are written in.
locales: [en, el]
# defaultLocale: en
# localesDir: locales
```

### 1.2 Entry manifest — `entry.yaml`

The manifest is validated defensively.

```yaml
id: passive.resistor.rc0402-10k    # stable, repo-unique, decoupled from the path
revision: "1.1.0"                  # the revision THIS manifest represents
title: RC0402 10kΩ ±1% Thin-Film Resistor
category: passives/resistors       # optional; usually inherited from _folder.yaml
tags: ["0402", thin-film]          # merged with inherited tags
status: published                  # draft | published | deprecated | archived
summary: General-purpose 10 kΩ thin-film chip resistor.
updatedAt: "2024-03-12"
fields:                            # structured, category-specific parameters
  resistance_ohm: 10000
  tolerance_pct: 1
  package: "0402"
  power_w: 0.063
highlights: [resistance_ohm, power_w]  # headline `fields` keys; see §2.3
body: index.md                     # relative path to the body document
assets: [ … ]                      # see §4
references: [ … ]                  # typed links to other entries
guides: [ … ]                      # long-form articles; see §2.4
pinouts: [ … ]                     # pin definitions; see PINOUT.md
revisions:                         # metadata for revisions under revisions/
  - id: "1.0.0"
    releasedAt: "2023-01-01"
    status: deprecated
```

**Identity rule:** `id` is authoritative. The folder name is a human-readable
slug and may be renamed freely; links must use `id`, never the path. This is
what lets a repository be reorganised without breaking references.

### 1.3 Headline parameters — `highlights`

`fields` is an open, unordered map, so nothing in it says which parameters a
reader wants first. `highlights` is an ordered list of `fields` keys the
repository considers headline figures.

It is a **presentation hint only**: a renderer MAY surface these ahead of the
full specification table and MUST ignore keys that do not resolve, so pruning a
field can never break a manifest. Ordering is significant.

### 1.4 Guides — long-form articles

Where `body` is the reference documentation for a component, a guide is a
project-oriented walkthrough ("wire this to an ESP32 and read a tag"). Guides
are their own collection rather than an asset kind because they are editorial
content with their own prose, tags and reading metadata, and are rendered as
pages rather than downloaded.

```yaml
guides:
  - id: esp32-spi              # unique within the entry; used as the URL slug
    title: Reading a card UID with an ESP32
    summary: Wire the reader over SPI and read a tag from ESP-IDF.
    minutes: 25                # estimated reading time
    level: intermediate        # beginner | intermediate | advanced
    tags: [esp-idf, spi, c]
    body: guides/esp32-spi.md  # required; resolved like any repo path (§4)
```

`id` must be unique within the entry and `title` and `body` are required; the
rest are optional. A guide whose body file is missing keeps its metadata and
renders without content, matching how a missing entry `body` is handled.

### 1.5 Primary image — cover art for the sidebar

An entry may declare product photos, renders or symbols as ordinary `assets`
(§4) with `kind: image`. The **first** such asset, in declaration order, is the
entry's **primary image**: a renderer MAY surface it prominently — e.g. as
cover art in a sidebar — the same way `datasheet` is promoted out of the
assets list into the page header (§2.2).

```yaml
assets:
  - id: photo
    kind: image
    title: Product photo
    mimeType: image/webp        # required for repo/inline bytes to be served correctly
    location: { type: repo, path: assets/photo.webp }
```

Like `highlights`, this is a **presentation hint only**: it introduces no new
field or schema, an entry with no `kind: image` asset simply has no primary
image, and a renderer MUST NOT treat its absence as an error. `mimeType` is not
inferred from the file extension (see §4), so `repo`/`inline` image assets must
declare it explicitly or the served bytes will fall back to
`application/octet-stream`.

### 1.6 Pinouts

An entry may declare one or more pinouts: JSON files describing each pin's
function, its position on the package, and its wiring to common host boards.
The format is specified separately in [`PINOUT.md`](./PINOUT.md).

```yaml
pinouts:
  - id: module
    path: pinouts/module.json
```

---

### 1.7 Translations

A repository may be read in more than one language. `locales` in
`voltdocs.config.yaml` lists them (lower-case BCP 47 tags such as `en`, `el`,
`pt-br`); `defaultLocale` — the first entry of `locales` unless set — is the
language every plain file is written in. A repository without `locales` has one
locale, `en`, and none of this applies.

Translations are **sibling files**. Each translatable file gains a copy with the
locale before its extension; ids, fields, tags, asset locations and everything
else that is not prose come only from the original:

```
rfid-nfc/mfrc522/
├── entry.yaml            # the entry, in the default locale
├── entry.el.yaml         # Greek text overlay — marks the entry as translated
├── index.md
├── index.el.md           # Greek body
├── guides/esp32-spi.md
├── guides/esp32-spi.el.md
├── pinouts/module.json
└── pinouts/module.el.json
locales/
└── el.yaml               # Greek category and field labels (localesDir)
```

- **`entry.<locale>.yaml`** carries only text: `title`, `summary`, and per-id
  text for the lists the entry declares — `guides[{id, title, summary}]`,
  `assets[{id, title, description}]`, `pinouts[{id, title}]`. Items are matched
  by `id`; an id the entry does not declare is ignored. Its
  presence is what makes the entry *translated* into that locale
  (`Entry.translations`); an entry without one reads in the default locale even
  if some of its files have translations.
- **Bodies and guides** (`index.md`, `guides/*.md`) are translated whole, as
  `index.<locale>.md`. A missing translation falls back to the original **per
  file**, so a half-translated entry shows what is translated and English for
  the rest. `DocumentBody.locale` says which language a body was actually read
  in, so a site can say when a body lags behind its entry.
- **Pinouts** are translated by `<file>.<locale>.json`, which holds only text:
  `{ "title"?, "label"?, "pins": { "<pin id>": { "description"?, "level"?,
  "notes"?: ["…"] } } }`. Notes match the original's notes by position and keep
  their severity. Pin names, functions and layout are never translated.
- **Historical revisions** are translated independently: `revisions/1.0/` needs
  its own `entry.<locale>.yaml` and bodies.
- **`locales/<locale>.yaml`** holds display labels:
  `categories` maps a category path or a single segment (`wireless`,
  `wireless/2.4ghz`) to its label, and `fields` maps a field key or its base
  name without unit and min/max (`supply_voltage` for `supply_voltage_min_v`) to
  its label. Anything missing keeps the reader's default (the prettified slug).
  Adapters expose them as `RepositoryInfo.labels`.

Reading: `getEntry(id, { locale })` and `search({ locale })` return entries in
that locale when translated, else in the default locale; `Entry.locale` (and
`EntrySummary.locale`) says which. A regional tag falls back to its language
(`el-gr` → `el`); an unknown locale reads the default. Search matches the text
of the locale being read, ignoring case and accents.

---

## 2. Making every entry discoverable — regardless of depth

**Discovery is marker-based.** A directory *is* an entry if and only if it
contains an `entry.yaml`. The adapter walks the entire tree under `entriesDir`
and collects every marker file, so an entry twelve folders deep is indexed
exactly like a top-level one and participates in search and filtering on equal
footing.

Rules that keep this unambiguous:

- **Entries are leaves.** Once discovery finds an `entry.yaml` in a folder, it
  does not descend further looking for nested entries. Nesting is expressed
  through the *path*, not through nested entry folders.
- **Reserved subfolders** (`revisions/`, `assets/`) inside an entry are never
  treated as entries.
- **Dot-folders** (`.git`, `.github`, …) are skipped.
- At `setup()`, all discovered entries are loaded into one flat index keyed by
  `id`. Search operates over that flat index, so folder depth has zero effect on
  whether an entry is found — it only affects the `category` used for grouping.

### 2.1 Folder defaults — `_folder.yaml`

To keep deeply-nested entries consistent **without repeating metadata in every
manifest**, any folder may carry an optional `_folder.yaml`:

```yaml
category: passives/resistors
tags: [passive, resistor]
```

Defaults accumulate down the path: `category` is overridable by a closer folder
or by the entry itself; `tags` are **merged** (union) all the way down. An entry
can always override its inherited category and add its own tags. This gives one
DRY place to declare shared structure per branch of the tree.

---

## 3. One structure for media, downloads and reference links

A component's supporting artefacts — a datasheet PDF, a schematic symbol, a "buy
it here" link, a 3D model — may live **inside** the repository, on an external
CDN/object store, or be embedded inline. Rather than a distinct rule per folder
or per kind, **every** artefact is one `Asset` with a discriminated `location`:

```ts
type AssetLocation =
  | { type: 'inline';   data: string; encoding: 'utf8' | 'base64' }
  | { type: 'repo';     path: string }      // tracked inside the repository
  | { type: 'external'; url: string };      // CDN, object store, vendor site
```

```yaml
assets:
  - id: datasheet
    kind: datasheet
    location: { type: repo, path: assets/datasheet.pdf }
  - id: buy-digikey
    kind: reference                          # a link is just an asset
    location: { type: external, url: https://www.digikey.com/… }
  - id: symbol
    kind: image
    location: { type: inline, encoding: utf8, data: "<svg…/>" }
```

Because the shape is uniform, media, downloads and links all flow through the
same indexing, rendering and `resolveAsset()` path — no folder needs a bespoke
case. `resolveAsset()` returns bytes for `inline`/`repo` locations and hands back
the URL for `external` ones (the caller decides whether to fetch or redirect).

**In-repo path resolution:** a `repo` path is relative to the entry folder by
default; a leading `/` makes it repo-root-relative (for shared assets). Paths
that escape the repository root are rejected.

**Large binaries** (STEP models, gerbers, high-res renders) should prefer
`external` object storage or **Git LFS**; keeping multi-megabyte binaries in git
history bloats every clone. The `bytes` and `checksum` fields let the UI show
sizes and verify integrity without downloading.

---

## 4. Revisioning

Two independent axes of history exist; the spec keeps them distinct:

1. **Component revision** (user-facing, semantic): silicon rev, spec
   change, errata. Modelled explicitly with `revision` + `revisions/<id>/`.
2. **Editorial history** (who fixed a typo when): this is *git's* job — commit
   history — and is deliberately **not** modelled in the manifest.

### 4.1 Component revisions on disk

- The entry folder's `entry.yaml` is the **current / default** revision. Its
  `revision:` field names that revision id.
- Historical revisions live under `revisions/<revisionId>/`, each with its own full
  `entry.yaml` (and body/assets). `getEntry(id, { revision })` loads from there.
- `listRevisions(id)` unions three sources: the current revision, the manifest's
  declared `revisions:` list, and any `revisions/*` directories present on disk.
- Revision ids are opaque strings (`"1.1.0"`, `"rev-C"`, `"2024-05"`); ordering
  uses `releasedAt` when present, otherwise the id.

### 4.2 Non-trivial cases the spec must (and does) account for

| Case | Handling |
|---|---|
| **Variants vs revisions** — a part sold in several packages / tolerance grades that coexist *at the same time* | These are **separate entries** (distinct ids), optionally linked with `references` (`relation: variant-of`). Revisions are a *time* axis; variants are a *selection* axis — conflating them breaks search. |
| **Deprecation & supersession** | `status: deprecated \| archived` plus `RevisionInfo.supersedes` forms a revision chain; a `references` link with `relation: replaced-by` points to the successor entry. |
| **Cross-references between components** | `references: [{ targetId, relation, revision? }]` — typed, id-based, optionally revision-pinned (e.g. `recommended-footprint`, `see-also`). |
| **Path renames / reorganisation** | Identity is `id`, never the path, so moving a folder never breaks links or search. |
| **Duplicate ids** | Detected at `setup()` and rejected with a clear error — ids must be unique across the whole repo. |
| **Draft / unpublished work** | `status: draft`; callers filter with `Query.status`. |
| **Deleted entries** | Removing the folder removes the entry at the next `setup()`. Where downstream indexes must learn of deletions, keep a tombstone entry with `status: archived` rather than deleting outright. |
| **Localisation (i18n)** | Sibling translation files with per-file fallback; see §1.7. |
| **Schema evolution** | `schemaVersion` in the config lets adapters migrate or refuse an unknown version rather than mis-parse it. |
| **Private / access-controlled repos** | Handled *below* the adapter: the git checkout is produced with the caller's credentials. Per-entry visibility can be layered via `fields`/`status` and a filtering wrapper adapter. |

---

## 5. Other considerations captured by the spec

- **Structured data in a free-form store.** Freedom of folder layout is
  preserved, but every entry must still provide a validated `entry.yaml`. The
  open `fields` map carries category-specific parameters through one channel, so
  search and filtering work generically without the software knowing about
  "resistors" vs "connectors".
- **Field schemas (optional, forward-looking).** A repository may ship JSON
  Schemas per category (e.g. `schemas/resistor.schema.json`) to validate
  `fields`. v1 treats `fields` as an open map; schema validation is an additive,
  non-breaking future step.
- **Capabilities over assumptions.** `RepositoryInfo.capabilities` lets a
  read-only or search-less backend advertise its limits instead of failing at
  call time.
- **Consistent query semantics.** Because every adapter can defer to
  `runQuery`, a query written against a git repo behaves the same against an API
  adapter — essential when organisations mix private and shared sources.
- **Revision pinning.** `RepositoryInfo.revision` records the connected snapshot
  (e.g. a git commit sha), so a rendered site is reproducible.

---

## 6. Conformance checklist

A repository conforms to `schemaVersion: 1` when:

1. A valid `voltdocs.config.yaml` exists at the root.
2. Every entry folder contains an `entry.yaml` with a non-empty, unique `id`,
   `title`, and `revision`.
3. Entry folders are leaves (no entry nested inside another entry).
4. All `assets[].location` values are one of `inline` | `repo` | `external`,
   and every `repo` path stays within the repository root.
5. `references[].targetId` values refer to ids that exist in the repository.
6. Historical revisions, if any, live under `revisions/<id>/` with their own
   `entry.yaml`.
7. Every declared pinout conforms to [`PINOUT.md`](./PINOUT.md) §6.
8. Every locale in `locales` is a valid tag, and every translation file
   (`*.<locale>.*`) names a locale the config lists and matches a file the
   entry declares (§1.7).
