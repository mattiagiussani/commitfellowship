# Shared asset management

Shared assets are reusable, authorized resources for agents across tasks and environments: brand guidelines, graphics, logos, templates and previews. An asset is not an implicit authorization to publish or modify it. Use a canonical, versioned location accessible to the authorized agents, rather than depending on one operator's filesystem.

## Discovery

A task may declare a brand identifier:

```yaml
branding: example-brand
```

This fictional identifier resolves to `shared/assets/branding/example-brand/MANIFEST.json` in the designated workspace. Read its README and guidelines. Check availability, version, restrictions and integrity before use. Record the commit and assets actually consumed in the report. If the client cannot retrieve binary files, report the limitation or request an authorized transfer. Do not invent missing logos, files or evidence of access.

The public protocol repository is not a storage location for private materials. A consuming workspace may be private or public, depending on its contents and publication rights. If another authorized asset repository is used, specify its canonical reference and revision in the task. Do not publish restricted links or paths in a public issue.

## Suggested layout

```text
shared/assets/branding/<brand>/
  README.md
  GUIDELINES.md
  MANIFEST.json
  source/
  logos/
  backgrounds/
  graphics/
  templates/docx/
  templates/pptx/
  previews/
```

Create directories only as authorized resources are added. Preserve original formats where practical, distinguish originals from derived files, deduplicate identical content and retain provenance. A presentation is not automatically a comprehensive brand guide or permission to redistribute all its media. Preserve logo proportions and transparency.

## Manifest contract

Use JSON with schemaVersion "1.0", brand, status (pending-import, partial, ready), guidelines, source, typography, colors, assets and templates. Source records identify the original material, its status and provenance; include sizeBytes and sha256 only when actually verified. Every available asset or template records id, relative path, category, format, sha256, sizeBytes, provenance and usage restrictions. Record width, height, background and derivedFrom where applicable.

Paths must be relative to the brand directory and must stay within it. Keep local drive paths and temporary access URLs out of the manifest. A manifest entry is not proof that the file exists: verify actual bytes against SHA-256. A partial manifest may contain usable resources even when the original cannot be shared. The fictional [example manifest](../shared/assets/branding/example-brand/MANIFEST.json) intentionally lists no available assets.

## Import and maintenance

- Assign a specific task and writer. Verify the destination's visibility and the rights to publish each resource. Inspect source documents, hidden content, notes, metadata, embedded objects, external references and media before transfer. Do not publish confidential material, credentials or fonts without redistribution rights. When uncertain, retain the source in its authorized environment and record a sanitized limitation.
- Preserve authorized originals and document extraction or rendering methods, restrictions and hashes. Do not execute embedded objects merely to inspect them. Publish only reviewed, necessary resources.
- Update the manifest and guidelines alongside the resources; verify availability and hashes through an independent authorized checkout or retrieval. Local existence alone does not establish shared availability.
- Prefer ordinary Git for modest files. Evaluate repository size, Git LFS or authorized object storage separately if needed; no storage service is required by the protocol.
- Consumers are read-only unless explicitly tasked with maintenance. Do not duplicate master assets across projects. Derived templates require visual validation; they do not automatically replace original materials.
- When a necessary asset is missing or restricted, state the limitation and use only an authorized, clearly described fallback.

No automatic synchronization, asset extraction pipeline or technical access-control mechanism is introduced here. The workspace's actual permissions and publication rights remain authoritative.
