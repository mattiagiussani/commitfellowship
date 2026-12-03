# Shared asset management

Shared, versioned resources allow agents on different hosts to reuse authorized logos, templates, backgrounds and graphics without depending on an operator's local filesystem. Choose repository visibility and access rights appropriate to the material. A private repository does not itself grant publication rights.

## Discovery

A task may declare:

```yaml
branding: example-brand
```

This fictional slug resolves to shared/assets/branding/example-brand/MANIFEST.json, README.md and GUIDELINES.md. Verify actual availability, permitted use and revision. Consumers are read-only unless explicitly assigned maintenance. Report the commit and assets used; never invent missing files or logos. If binary access is unavailable, report the limitation or request an authorized transfer.

## Layout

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

Create directories only when needed. Preserve original vectors, aspect ratios and transparency; identify derivatives. Deduplicate identical content while preserving provenance.

## Manifest

JSON schema convention 1.0: brand, status (pending-import, partial, ready), guidelines, source, typography, colors, assets and templates. Each available asset or template records id, relative path, category, format, sha256, sizeBytes, provenance and usage restrictions; optionally width, height, background and derivedFrom. Source metadata identifies authorized originals and their availability. Paths must be relative to the brand directory, without traversal, local drive paths or temporary access URLs. Hashes must be computed from actual bytes. Do not list absent assets as available.

## Import and reuse

Assign one authorized writer. Inspect originals, metadata, notes, hidden content, relationships, embedded objects and third-party material before publishing. Do not transfer credentials, restricted data, proprietary content or font files. Retain uncertain or unauthorized originals outside the shared repository; publish only authorized extracts. Use ordinary Git for modest binaries; evaluate large-file storage separately. Verify remote retrieval and hashes independently of the original local path. Update the manifest and guidelines together with the assets. Validate derived templates visually. A partial catalog can be sufficient for a task; report remaining limitations. No automatic synchronization or asset access enforcement is provided.
