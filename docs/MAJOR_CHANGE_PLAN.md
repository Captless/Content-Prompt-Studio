# Major Change Plan: OFM Control Panel → Alina Prompt Studio

**Status:** Approved — ready for implementation (finalized 2026-12-27)  
**Repository:** `Captless/OFM-Control-Panel-v1`  
**Planning baseline:** Current `main` branch inspected on 2026-12-27  
**Primary objective:** Remove image/video generation execution and refocus the application into a structured, reusable prompt-generation workspace for Alina Sky.

---

## 1. Executive Summary

The application will stop generating media. It will become a prompt-production tool that helps configure a shoot, assemble high-quality prompts, review/edit them, and save reusable configurations.

The primary workflow will retain the spirit of the existing **Configure Your Shoot → Review Prompts** experience, but replace the current single-purpose generation configuration with two distinct SFW content destinations:

1. **Socials** — prompts for public social-media content such as Instagram, TikTok, and X.
2. **Fanplace** — prompts for teasing, seductive, non-nude subscriber content. The visual direction can be more intimate and suggestive than public social content, but must remain non-explicit and non-nude.

Both destinations use a shared prompt-building foundation and Alina identity configuration, while exposing different creative controls, defaults, prompt rules, and output guidance.

This is a major refocus, not a rewrite. Preserve the current Python standard-library backend, vanilla HTML/CSS/JS frontend, and existing local-first configuration patterns unless repository inspection during implementation proves a specific change is necessary.

## 2. Product Direction

### New product responsibility

**Alina Prompt Studio** is a local workspace for planning Alina's content shoots and generating reusable prompts for external image/video generation tools.

It should help answer:

- What kind of content am I making?
- Which platform or destination is it for?
- What should Alina wear?
- Where is the shoot taking place?
- What pose, framing, camera style, and lighting should be used?
- What should remain consistent about Alina?
- What exact prompt should I copy into an external generation tool?

### Explicitly out of scope

The application will no longer:

- Call WaveSpeed image-generation endpoints.
- Call Kling, Wan, or other video-generation endpoints.
- Submit generation jobs, poll generation progress, or download generated media.
- Display generation balances, per-image costs, or provider-generation status.
- Manage generated-media output folders as a core workflow.
- Upscale, enhance, or otherwise process generated media.

The application will not attempt to become a ComfyUI replacement or a general-purpose media-generation platform.

### Important distinction

Prompt generation remains a core feature. Removing the media-generation feature must not remove the existing ability to build prompts from structured configuration.

## 3. Proposed Information Architecture

Keep navigation compact and focused.

### Primary navigation

1. **Configure Shoot**
2. **Prompt Library**
3. **Alina Identity**
4. **Settings**

Do not retain the current Generate / Captions / Outputs navigation unchanged.

### Configure Shoot hierarchy

The Configure Shoot page begins with a destination selector:

- **Socials**
- **Fanplace**

Both are SFW workflows. Fanplace is a destination/content style, not an NSFW mode.

The selected destination changes the available controls, defaults, guidance, prompt template, and validation rules. It should not create two unrelated applications or duplicate the shared prompt engine.

### Suggested user flow

1. Open Configure Shoot.
2. Select Socials or Fanplace.
3. Select a shoot preset or start from scratch.
4. Configure the shoot using destination-specific controls.
5. Choose how many prompt variations to prepare.
6. Build prompts.
7. Review, edit, copy, regenerate individual variations, or save the configuration as a reusable preset.
8. Optionally export the prompt set as a text or JSON file.

There is no Generate Media, Confirm Generation, progress, or Results step.

## 4. Configure Shoot: Shared Foundation

The following concepts should be shared by both destinations where appropriate:

- Alina identity/reference selection.
- Scene/location.
- Outfit and individual garment details.
- Pose and body positioning.
- Camera style and framing.
- Lighting.
- Time of day.
- Hair and makeup.
- Expression and mood.
- Photography/video style.
- Prompt count/variation count.
- Negative instructions / things to avoid.

The existing controls for vibe, camera style, lighting, time of day, top category, bottom category, and count are useful starting points. They should be audited and improved rather than copied blindly.

### Shared identity instructions

The prompt builder should consistently include the selected Alina identity instructions. These should be editable in Alina Identity, not manually re-entered for every shoot.

Identity instructions should cover only established, approved character attributes. Avoid hardcoding unsupported physical details into new defaults.

### Prompt composition

Build each prompt from named sections rather than one opaque string assembled from scattered random fragments.

Recommended sections:

1. Character identity
2. Shoot intent / destination
3. Outfit
4. Pose and expression
5. Environment
6. Camera and framing
7. Lighting
8. Realism / photographic qualities
9. Continuity constraints
10. Negative instructions

The final prompt should read naturally, avoid contradictory instructions, and avoid repeating the same quality terms excessively.

### Prompt draft persistence

The current `/api/prompts/generate` handler writes generated prompt jobs into `pipeline/promptbank_*.json`, because those files feed the old media-generation pipeline. That coupling must be removed. In the new design, the prompt-build endpoint should return structured prompt drafts directly and must not write into the retired pipeline directory. Persist only when the user explicitly saves a prompt or preset, using the application's existing local settings/data patterns with a clear schema. Temporary unsaved drafts may remain client-side for the current session.

## 5. Socials Workflow

**Purpose:** Create public-facing, platform-appropriate content prompts.

### Socials-specific controls

Proposed controls:

- Platform: Instagram, TikTok, X, Other.
- Content format: Photo, Reel/video concept, Story, Carousel image.
- Content concept: Mirror selfie, outfit check, GRWM, casual selfie, lifestyle, streetwear, coffee outing, bedroom/lifestyle, short-form trend, or custom.
- Camera: Front-camera selfie, mirror selfie, rear-camera candid, tripod/self-timer, third-person lifestyle shot.
- Aspect ratio: Platform-aware default, editable where relevant.
- Scene/location.
- Outfit category and garment details.
- Pose/action.
- Expression/mood.
- Lighting and time.
- Realism style: casual smartphone, candid, lightly editorial, or custom.
- Variation count.

### Socials prompt rules

- Default toward natural, believable, platform-appropriate content.
- Avoid making every image look like a polished fashion campaign.
- Encourage variation in camera distance, composition, location, and action.
- Prefer specific garment descriptions over vague labels such as “goth outfit”.
- Do not force every output into a mirror selfie or bedroom scene.
- Include vertical 9:16 guidance for Reel/video concepts when appropriate; do not force 9:16 onto every photo format.
- For video concepts, generate a video prompt/shot description only. Do not call a video model.

### Socials output

Each result should identify its platform and format and provide a complete copyable prompt. For video concepts, optionally provide separate **Scene**, **Action**, **Camera Movement**, and **Continuity** fields to make the prompt easier to use in Kling or another external tool.

## 6. Fanplace SFW Workflow

**Purpose:** Create more intimate, teasing, seductive, subscriber-oriented prompts while remaining non-nude and non-explicit.

Fanplace should use the same shared shoot foundation, with a distinct creative profile and more suitable controls.

### Fanplace-specific controls

Proposed controls:

- Content concept: teasing selfie, intimate portrait, outfit reveal (fully clothed), bedroom photoshoot, mirror photoshoot, lingerie-inspired fashion styling where non-explicit, close-up portrait, playful pose, or custom.
- Setting: bedroom, dressing area, bathroom mirror, sofa/living space, studio, or custom.
- Outfit/styling: selectable categories plus detailed custom garment description.
- Pose: seated, standing, leaning, over-the-shoulder, mirror pose, relaxed lying-down fashion pose, or custom.
- Framing: close-up, waist-up, three-quarter, full-body.
- Mood: playful, confident, mysterious, flirtatious, soft, moody.
- Lighting: warm bedside light, soft window light, dim ambient light, direct flash, or custom.
- Variation count.
- Optional set consistency: keep outfit, location, lighting, and styling consistent across a multi-image set.

### Fanplace prompt rules

- More intimate and suggestive than Socials, without becoming explicit.
- Keep the character fully clothed; no nudity or exposed intimate areas.
- No sexual acts or explicit sexual descriptions.
- Avoid explicit anatomical emphasis.
- Emphasize styling, expression, pose, atmosphere, framing, and visual storytelling.
- Avoid generic “sexy” filler. Use specific clothing materials, garment construction, accessories, and scene details.
- Support coherent multi-image sets where each image has a distinct pose or framing but shares the same shoot identity.

### Fanplace output

A generated prompt set should include:

- Shoot title/theme.
- Shared shoot description.
- Individual prompt variations.
- Optional set order (cover, main shot, alternate angle, close-up, etc.).
- A consistency note identifying details that must remain unchanged across the set.

Fanplace is a content destination preset within SFW mode. Do not introduce a general NSFW mode as part of this change.

## 7. Prompt Review and Editing

Replace the existing Configure → Preview → Generate → Results sequence with:

**Configure → Prompt Review**

The review screen should support:

- Readable prompt cards.
- Edit prompt text directly.
- Copy one prompt.
- Copy all prompts.
- Regenerate one variation without discarding the entire set.
- Remove a variation.
- Reorder variations if useful.
- Save the shoot configuration as a preset.
- Save an edited prompt to the Prompt Library.
- Export a prompt set as `.txt` or `.json`.

The review screen must never show a media-generation action.

Do not silently overwrite user-edited prompt text when a control changes. If the user changes the configuration after prompts are built, make it clear that rebuilding will replace the current generated draft; preserve edits until the user confirms.

## 8. Prompt Library and Reusable Shoot Presets

The existing prompt-bank concept is worth retaining, but its current pools are oriented around the old image-generation pipeline.

Refocus it into reusable, destination-aware configuration.

### Prompt Library should support

- Built-in Socials presets.
- Built-in Fanplace presets.
- User-created presets.
- Duplicate/clone preset.
- Rename and describe preset.
- Edit preset controls and prompt components.
- Delete custom preset.
- Import/export presets.
- Mark a preset as a favorite or frequently used, if the current UI can support this without unnecessary complexity.

### Preset metadata

Each preset should have:

- Stable ID.
- Name.
- Description.
- Destination (`socials` or `fanplace`).
- Schema/version.
- Configuration values.
- Created/updated timestamps.

### Data compatibility

The existing prompt banks are stored in local settings as partial overrides of named pools. Do not discard existing user banks.

Plan a migration or compatibility layer:

- Preserve existing bank data.
- Keep a backup before any schema migration.
- Map compatible old pools to the new shared or destination-specific fields where possible.
- Leave unmappable legacy values intact in an archive/legacy field or provide export before migration.
- Never silently delete user-created banks.

The current pool editor may be adapted rather than replaced if its existing capabilities remain useful.

## 9. Alina Identity

Refocus the existing identity settings around prompt consistency, not media-generation API requirements.

### Identity settings

- Character display name.
- Primary reference image/path or reference-library entry.
- Identity description.
- Stable appearance details.
- Hair and makeup defaults.
- Identity-lock instructions.
- Optional additional approved references with labels such as face, profile, full-body, or style.

The application may store local reference-image paths and metadata, but this change does not require image generation, image hosting, or automatic uploading to WaveSpeed.

Do not invent a LoRA workflow. LoRA training and model management are future possibilities, not part of this implementation.

## 10. Existing Features: Keep, Refactor, Remove, Defer

| Existing component | Decision | Reason |
|---|---|---|
| Configure controls | Refactor | Become Socials/Fanplace shoot builders |
| `/api/prompts/generate` | Keep and evolve | Core prompt-building endpoint |
| `pipeline/prompt_bank.py` | Refactor | Shared and destination-specific prompt composition |
| Prompt bank editor | Refactor | Become Prompt Library / preset management |
| Alina identity settings | Refactor | Identity prompt configuration and reference metadata |
| WaveSpeed image/video clients | Remove from active application | No media-generation calls |
| `/api/run/photo` and pipeline subprocess | Remove from active application | No image-generation execution |
| Generation progress/status UI | Remove | No jobs to monitor |
| Balance and per-image cost UI | Remove | No provider generation spending |
| Outputs browser/media deletion | Remove from primary app | No generated media is produced here |
| Caption generator | Defer / optional future utility | Not central to the new prompt-only scope; avoid carrying unrelated UI into the focused MVP |
| Theme/settings infrastructure | Keep | Still useful |
| Activity log | Refocus | Record prompt/preset actions, not generation runs |
| Multi-account WaveSpeed settings | Remove from primary UI; preserve credentials/data in migration backup | No longer needed for the primary workflow |
| Existing prompt-bank data | Preserve and migrate | User data must not be lost |

Removal means removal from active product behavior and navigation. Physical deletion of old modules should happen only after dependency checks and migration/backup decisions.

## 11. Backend and API Direction

Preserve the existing Python `http.server` architecture for this change. Do not introduce a new framework or database without a demonstrated requirement.

### Keep/evolve

- `POST /api/prompts/generate` — build prompt drafts from a validated destination-specific configuration.
- Prompt-bank/preset CRUD endpoints — evolve to support destination metadata and versioned schemas.
- Identity settings endpoints — remove generation-provider upload assumptions; support local identity metadata/reference handling.
- Import/export endpoints — support the new preset schema.

### Remove from active routes

- `POST /api/run/photo`
- Pipeline progress polling.
- Balance/account endpoints used only by generation UI.
- Media output deletion/editing endpoints if no remaining feature uses them.
- WaveSpeed generation-only account routes.

### API contract principles

- Validate destination against the supported values: `socials`, `fanplace`.
- Validate input types and allowed enum values server-side.
- Enforce reasonable prompt count limits.
- Return structured prompt objects, not only opaque strings.
- Include the destination, format, variation index, prompt text, and optional structured sections.
- Keep prompt assembly deterministic when an explicit seed is provided; otherwise use controlled variation.
- Return useful validation errors for unsupported or missing fields.
- Do not accept arbitrary file paths from the client.

Example response shape (illustrative, not a final locked contract):

```json
{
  "ok": true,
  "destination": "socials",
  "prompts": [
    {
      "id": "draft-id",
      "title": "Casual mirror outfit check",
      "format": "photo",
      "prompt": "Complete assembled prompt...",
      "sections": {
        "identity": "...",
        "outfit": "...",
        "pose": "...",
        "environment": "...",
        "camera": "...",
        "lighting": "..."
      }
    }
  ]
}
```

## 12. Frontend Direction

Keep the existing vanilla JavaScript module structure unless inspection shows it is no longer appropriate.

Likely frontend responsibilities after refactor:

- `layout.js`: navigation and section routing.
- `settings.js`: application settings and Alina identity.
- `promptBanks.js`: Prompt Library and preset editing.
- `generation.js`: rename/refactor into shoot configuration and prompt review; remove all generation-execution state.
- `captions.js`: remove from primary navigation and defer.
- `outputs.js`: remove from primary navigation and retire if no remaining consumer.
- `apiProviders.js`: remove from active UI if no active provider integration remains.
- `init.js`: initialize the new focused application and load required data.

Avoid creating a large single JavaScript file or duplicating separate Socials and Fanplace implementations. Share components and prompt-building logic; use destination-specific configuration schemas and templates.

## 13. Data, Migration, and Backups

Before implementation:

1. Inspect actual local settings/data files and current endpoint consumers.
2. Identify existing prompt banks, active bank, identity configuration, caption banks, and provider credentials.
3. Define a versioned migration.
4. Back up existing settings and prompt-bank data before writing migrated data.
5. Keep old output files untouched unless the user separately requests cleanup.
6. Do not commit API keys, `.env`, local settings, or generated personal data.

The new application should continue to work locally without requiring a WaveSpeed API key.

## 14. Implementation Phases

### Phase 0 — Repository audit and migration design

- Re-read current AGENTS.md and relevant codemaps.
- Trace every current generation-related frontend function and backend route.
- Identify all consumers of WaveSpeed clients, output directories, caption tools, and prompt-bank functions.
- Inspect the actual local data format before designing migration.
- Finalize API schemas and preset schema.

**Exit criteria:** No unknown dependencies remain for the features being removed; migration and preservation strategy is documented.

### Phase 1 — Remove media-generation execution

- Remove Generate step and Results step from the workflow.
- Remove Confirm Generation and Cancel Generation actions.
- Remove generation polling/progress state.
- Remove balance, per-image cost, and provider status UI.
- Disable/remove image/video execution routes and subprocess orchestration.
- Remove generation-only provider calls from active code paths.
- Preserve prompt preview/build functionality.

**Exit criteria:** The app can build, review, edit, copy, and export prompts without a WaveSpeed key or external generation request. No media-generation endpoint can be triggered from the UI.

### Phase 2 — Introduce destination selection

- Add Socials and Fanplace destination selection.
- Define destination-specific configuration schemas.
- Preserve shared identity, outfit, scene, camera, pose, and lighting controls.
- Ensure switching destinations updates relevant controls and defaults without losing unrelated draft values unexpectedly.

**Exit criteria:** Both destinations can independently configure and build valid prompt drafts.

### Phase 3 — Rebuild prompt composition

- Refactor the existing prompt-bank builder into shared composition plus destination-specific templates.
- Improve garment specificity and fabric realism instructions.
- Improve natural/candid photography controls.
- Add structured video-prompt output for external tools without calling video APIs.
- Add multi-image set consistency for Fanplace.
- Add validation and sensible defaults.

**Exit criteria:** Prompts are readable, non-contradictory, destination-appropriate, and generated from validated configuration.

### Phase 4 — Prompt Review and Prompt Library

- Build the prompt review experience.
- Add edit/copy/copy-all/remove/reorder actions.
- Add per-variation regeneration.
- Add save-as-preset and save-to-library actions.
- Add preset import/export and destination filtering.

**Exit criteria:** A user can repeatedly create, refine, save, reopen, and reuse shoot configurations and prompts.

### Phase 5 — Identity and settings refactor

- Convert identity settings from generation-provider identity upload to prompt identity configuration.
- Add labeled reference metadata where supported.
- Remove WaveSpeed account management from the main UI.
- Ensure the app does not require API credentials for core use.

**Exit criteria:** Identity settings work locally and are injected consistently into prompts.

### Phase 6 — Cleanup, documentation, and QA

- Remove dead generation modules and imports only after dependency verification.
- Update AGENTS.md, root codemap, webui codemap, docs, and changelog.
- Update CI syntax/import checks.
- Add tests for destination validation, prompt composition, preset migration, and API contracts.
- Run frontend syntax checks and backend compile/tests.
- Test with no `.env` and no WaveSpeed API key.
- Verify old settings and prompt banks remain recoverable.

**Exit criteria:** All acceptance criteria pass; no active media-generation path remains.

## 15. Acceptance Criteria

### Product behavior

- [ ] The application is clearly a prompt-generation workspace, not a media generator.
- [ ] Socials and Fanplace are selectable SFW destinations.
- [ ] Socials has platform-aware content and format controls.
- [ ] Fanplace supports teasing, seductive, fully clothed, non-nude prompts.
- [ ] Shared identity and shoot controls are reused appropriately.
- [ ] Destination-specific prompt rules are applied consistently.
- [ ] Prompt review supports edit, copy, copy-all, remove, and useful variation management.
- [ ] Users can save and reuse destination-aware shoot presets.
- [ ] Users can export prompt sets.
- [ ] The app works without a WaveSpeed API key or network access to a generation provider.

### Removal

- [ ] No image/video generation button or execution workflow remains.
- [ ] No generation progress, generation results, or media-generation polling remains.
- [ ] No generation balance or per-image cost UI remains.
- [ ] No active frontend call can invoke the old media-generation route.
- [ ] No active backend route can launch the old media-generation pipeline.

### Data and reliability

- [ ] Existing prompt banks are backed up and migrated or remain exportable.
- [ ] Existing Alina identity settings are preserved or mapped safely.
- [ ] Existing outputs are not deleted by this refactor.
- [ ] No API credentials or local personal data are committed.
- [ ] Invalid destination/configuration values are rejected server-side.
- [ ] Prompt generation and preset CRUD have automated tests.
- [ ] Documentation matches the implemented architecture.

## 16. Risks and Decisions to Resolve Before Implementation

1. **Fanplace terminology:** Confirm whether the app should display “Fanplace” exactly or use a more generic “Subscriber Content” label with Fanplace as a platform option.
2. **Caption generator:** Decide whether to remove it entirely from this version or retain it as a small separate utility. Recommendation: hide/defer it for the focused first release; do not mix it into Configure Shoot.
3. **Prompt Library scope:** Decide whether saved prompts and reusable shoot presets should be separate entities. Recommendation: yes. A preset stores configuration; a saved prompt stores the actual assembled/editable text.
4. **Reference images:** Decide whether Alina Identity should support multiple local reference images now or only retain the current primary reference image plus descriptive identity instructions. Recommendation: support labeled references if the current file-handling approach makes this straightforward; do not build image hosting.
5. **Platform list:** Confirm which Socials destinations are required at launch. Proposed default: Instagram, TikTok, and X.
6. **Video prompt output:** Confirm whether Socials should support video prompt/shot-list generation in the first release. Recommendation: yes, but text-only; no Kling/Wan API integration.
7. **Legacy WaveSpeed settings:** Recommendation: remove provider UI and runtime dependency from the new workflow, but preserve existing credentials in the local backup/settings migration rather than deleting them silently.

## 17. Recommended MVP Decisions

Unless changed during plan review, the recommended first implementation is:

- One application, one shared prompt engine.
- Two SFW destinations: Socials and Fanplace.
- Socials supports photo and text-only video prompt formats.
- Fanplace supports non-nude, fully clothed, teasing photo-set prompts.
- Shared Alina identity settings and shared shoot primitives.
- Separate destination-specific templates and validation.
- Prompt review with editing and copy actions.
- Prompt Library with saved prompts and reusable shoot presets.
- Local persistence using the existing settings/preset storage patterns.
- No generation APIs, no WaveSpeed requirement, no media outputs, no LoRA training.
- Caption generator deferred from the MVP.
- Preserve old user data and output files.

## 18. Definition of Done

The refactor is complete when the application has become a dependable prompt-production workspace: select a destination, configure a shoot, produce coherent prompt variations, refine them, save reusable presets, and copy/export the result for use in external tools.
