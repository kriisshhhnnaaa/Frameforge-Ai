![FrameForge AI — editorial cover](docs/portfolio/cover.svg)

# FrameForge AI

**Long-form footage. Short-form stories.**

## Product overview
FrameForge AI is a concept for reducing the manual work involved in turning podcasts, interviews and streams into short vertical videos. The target workflow is one authorized source video producing a collection of reviewable clips.

## Intended workflow
1. Import footage the user owns or is authorized to process.
2. Transcribe audio with timestamps.
3. Identify candidate segments using transcript and scene information.
4. Rank candidates by relevance, coherence and opening strength.
5. Reframe for vertical viewing, add captions and render previews.
6. Allow human review before export or optional publishing.

## Proposed system design
| Component | Responsibility |
|---|---|
| Ingestion | Validate source and permissions |
| Transcription | Produce timestamped text |
| Ranking | Suggest candidate intervals |
| Editing | Crop, caption and assemble clips |
| Rendering | Encode output with FFmpeg |
| Review | Approve or reject suggested edits |

## Editing requirements
The design targets 60- and 120-second clips where appropriate, readable captions, consistent audio levels and subject-aware framing. A candidate should retain enough context to stand alone. Automatic publishing would require explicit account authorization and user controls.

## Evaluation
Measure timestamp accuracy, caption synchronization, crop stability, semantic coherence and rendering failures. Virality cannot be guaranteed by a ranking model.

## Recovery status
This is recovered product documentation, not a functioning editing service. No model integration, rendering pipeline or publishing connection has been verified.

---

Project by Chaital Srivastava. Cover is editorial concept artwork, not an application screenshot.
