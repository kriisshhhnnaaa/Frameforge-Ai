# FrameForge AI

![FrameForge AI project identity](docs/portfolio/banner.svg)

**From long-form footage to reviewable short-form stories.**

> Project status: recovered product and engineering specification. The original application source is unavailable. The workflows below describe intended functionality, not a verified deployed editing service.

## Overview

FrameForge AI explores how automated video editing can reduce the repetitive work involved in converting podcasts, interviews, educational recordings and livestreams into short vertical videos. The product concept centres on a simple experience: provide an authorized long-form recording, identify promising moments, generate edited previews and review the resulting clips before publishing.

Traditional editing requires an operator to watch footage, identify useful segments, trim unnecessary material, adjust framing, synchronize captions and export multiple versions. FrameForge proposes a coordinated pipeline that performs these tasks as separate, inspectable stages. The goal is not to replace editorial judgment but to make the first pass faster and give creators a manageable collection of candidates.

The original concept targeted approximately ten clips from a suitable recording, with sixty-second and two-minute formats where appropriate. The number and duration should depend on the material rather than forcing every source into an identical output.

## Product experience

A creator begins by supplying a video file or a supported source reference. The application should establish that the creator has permission to process the material before starting an ingestion job. Once the source is available, the dashboard displays progress through transcription, candidate discovery, editing and rendering.

Each candidate should include its original timestamps, a short explanation of why it was selected and a preview of the proposed vertical edit. The creator can compare candidates, adjust boundaries and correct captions. Exporting a clip should not require publishing it immediately. A separate approval stage allows the creator to decide which clips are suitable for their audience.

The interface should distinguish a processing failure from a source that simply contains few useful moments. A recording with no coherent short segments should not produce misleading recommendations merely to satisfy a numerical target.

## Proposed architecture

![Editing workflow](docs/portfolio/workflow.svg)

| Module | Responsibility |
| --- | --- |
| Ingestion | Validate source permissions, media format and duration |
| Transcription | Produce timestamped speech segments |
| Candidate discovery | Identify coherent passages and potential hooks |
| Ranking | Compare candidate quality and diversity |
| Editing | Reframe footage, trim segments and compose captions |
| Rendering | Encode previews and final exports using FFmpeg |
| Review | Allow creators to approve, adjust or reject candidates |
| Publishing | Optional authorized delivery to supported platforms |

The architecture separates media processing from the user interface. A future backend would manage long-running jobs while the frontend presents their state. Each stage should produce a structured result that can be inspected and reused. This avoids retranscribing an entire recording whenever a creator changes a caption style or adjusts a clip boundary.

Job identifiers should remain stable across retries. A failed render should not create duplicate projects or publish duplicate content. Intermediate assets need documented retention rules, and users should be able to remove source footage and derived files when they are no longer needed.

## Media ingestion

The ingestion stage should inspect the actual media rather than trusting a filename extension. Video dimensions, audio streams, duration, frame rate and codec information influence later processing. A malformed or unsupported file should produce a clear error before consuming substantial rendering resources.

YouTube and Twitch references were considered in the original product concept. Any future integration must respect platform terms, content permissions and available authorized access methods. A public link does not automatically establish permission to download, edit or redistribute the recording. Direct uploads of creator-owned material provide a straightforward starting point for a reconstructed implementation.

Long recordings may require resource limits, resumable processing and temporary storage. The application should communicate these limits before a job begins. Source files should not be retained indefinitely without an explicit purpose.

## Transcription and temporal alignment

Accurate timestamps are essential because candidate selection, captions and final video boundaries all depend on the same timeline. The transcription stage should preserve segment start and end times, text and available confidence information. Word-level timing can support more precise caption animation where the transcription system provides it.

Speech recognition errors are especially important when a recording contains technical terminology, multiple speakers, background music or overlapping dialogue. The review interface should make caption correction easy rather than presenting generated text as authoritative.

Speaker separation is a possible enhancement, but the system should not claim to identify individuals without reliable evidence. Speaker labels can remain anonymous and editable. Silence detection and scene boundaries can supplement transcript information when choosing appropriate clip transitions.

## Candidate selection and ranking

A useful short clip needs more than a dramatic opening sentence. It should communicate an idea that remains understandable outside the original recording. Candidate discovery should therefore consider the surrounding context, sentence boundaries and whether the selected passage reaches a meaningful conclusion.

Ranking can combine signals such as opening clarity, topic relevance, speech continuity, visual stability and semantic completeness. Candidate diversity is also important: ten nearly identical excerpts offer less value than a smaller collection covering distinct ideas. Overlapping intervals should be identified so the creator can compare alternatives.

An AI-assisted ranking model could explain why it selected a segment, but its output should be treated as an editorial suggestion. A score is not a calibrated prediction of views or engagement unless independently validated. The original concept explored AI model integration; no particular model connection is verified in this repository.

## Automatic editing

The editing stage should translate an approved candidate into a vertical composition suitable for short-form viewing. A conventional target is a nine-by-sixteen aspect ratio, but the renderer should retain the original media and avoid destructive edits.

Subject-aware framing is intended to keep relevant speakers visible when converting horizontal footage into vertical clips. A stable crop is preferable to constant movement. When multiple speakers appear, the editor may need a wider composition, a split layout or deliberate changes in framing. Automatic tracking should have a manual override because visual importance cannot always be inferred from movement.

Captions should be readable against changing backgrounds, remain within platform-safe margins and avoid obscuring important faces or graphics. Styling options can include typography, emphasis and background treatments. The caption timeline must remain synchronized after trimming or changing playback speed.

Audio processing should preserve intelligibility and avoid clipping. Loudness normalization and silence trimming can be useful, but aggressive processing may remove intentional pauses or change the meaning of a passage.

## Rendering and export

FFmpeg is the proposed foundation for deterministic media rendering. A render configuration should describe the source interval, crop parameters, output dimensions, caption treatment and encoding settings. Keeping these parameters separate from the source makes edits reproducible.

Preview renders can use lower resource settings to support quick review. Final exports should use documented quality settings and preserve appropriate audio synchronization. A successful encoding operation alone is insufficient: the resulting file should be checked for expected duration, dimensions and playable audio and video streams.

Export names should be predictable and avoid overwriting unrelated files. A future batch export feature should report failures individually so one problematic candidate does not prevent access to all successful clips.

## Review and optional publishing

Human approval is an important boundary between generated material and public content. The creator should be able to inspect the final clip, correct misleading edits, adjust captions and confirm that the excerpt represents the original speaker fairly.

Instagram publishing was part of the original product vision. Any implementation would require supported account authorization, appropriate permissions and platform-specific validation. Account tokens should remain outside client-side bundles and public source control. Publishing should be a separate operation with explicit status, error handling and protection against duplicate submissions.

Generated captions and descriptions should be editable. The application should not claim that a post was published until the destination confirms the operation.

## Evaluation and quality assurance

A reconstructed system should be evaluated using authorized recordings with varied speakers, lighting conditions, aspect ratios and audio quality. Useful measurements include transcription accuracy, boundary alignment, crop stability, caption synchronization and rendering reliability.

Editorial evaluation should assess whether candidates remain understandable without the original context, whether their openings accurately represent their conclusions and whether the collection covers distinct topics. Processing time and resource consumption should also be recorded. These measurements are proposed acceptance criteria, not completed benchmark results.

## Visual direction

![FrameForge design palette](docs/portfolio/palette.svg)

The proposed interface combines a dark editorial workspace with violet accents, a clear video preview and a compact candidate timeline. Processing status should remain visible without distracting from review. The existing artwork illustrates design intent rather than a functioning application.

## Development roadmap

1. Restore a local upload and media inspection workflow.
2. Add timestamped transcription and deterministic candidate extraction.
3. Implement a basic vertical renderer with editable captions.
4. Build a candidate review interface and batch export controls.
5. Evaluate subject tracking and candidate ranking on authorized footage.
6. Introduce optional publishing only after security and permission checks.

## Limitations

The original source code, model integration and rendering pipeline have not been recovered. This repository does not currently establish a runnable application, working social account integration or measured editing performance. No guarantee of viral reach, engagement or revenue is made. The documentation preserves the product concept and provides a technical foundation for future reconstruction.

---

Project by Chaital Srivastava.

## Reconstructed reference code

[`reference/clip_ranker.py`](reference/clip_ranker.py) is a newly reconstructed, standalone python example illustrating one part of the proposed architecture. It is not recovered original source or a complete application. It has not been independently tested.
