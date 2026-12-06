# Framecut

Your video editing format, remembered.

Bring a phone recording or separate camera and microphone files. Choose a format, refine it with your agent, and keep your videos feeling like they have the same editor.

**Stable release.** Framecut includes a versioned format library and a creator-approved finished example. See the [example and test evidence](formats/elson-classic/EXAMPLE.md) for the editing target, checks performed and known limits.

[Watch the approved Elson Classic example](https://github.com/justelson/framecut/releases/download/v0.2.0/elson-classic-demo.mp4) · 2:47. See [what to reproduce and what was verified](formats/elson-classic/EXAMPLE.md). The public default is dialogue-only; the original image-change click is not bundled.

## Start

Tell your agent to install Framecut from this repository. The installation command is

    npx skills add justelson/framecut --skill framecut

Then say “Framecut, let's edit my video.”

Choose Elson Classic, bring your established format, browse the [format library](formats/README.md), learn from another creator's videos, or make something new. Customize any format in conversation. Private styles stay local unless you ask to publish them.

You need an AI agent that can access local files and run media tools. The agent handles dependency checks and editing commands. FFmpeg performs local rendering. Deepgram is the suggested transcription provider. It currently advertises $200 in free signup credits, checked December 5, 2026. Check [current terms and prices](https://deepgram.com/pricing). Your agent subscription or API usage is separate.

## Consistent editing

After you approve a style sample, Framecut saves a versioned local snapshot. New topics and upstream updates do not silently change your format. One-video instructions stay with that video. Permanent changes create a new approved version.

The agent inspects actual audio waveforms to remove even short unwanted delays at joins while protecting words and intentional delivery. It preserves the setup behind each point, a clear payoff and natural continuous performances. Caption order, raw speech continuity and protected framing have [executable timeline checks](references/timeline-checks.md), alongside source-image checks and review of the actual export. These checks support editorial judgment; they do not certify taste. Framecut works with short and long recordings.

## Formats

The [library](formats/README.md) is a free Git-backed catalog. Formats contain editorial guidance, settings, reference evidence and optional permitted assets. Large demos use release assets or video hosts rather than Git blobs. Contributions use pull requests. There is no backend or paid marketplace.

The first format is Elson Classic. The bundled utility validates the catalog, snapshots a format and checks snapshot integrity. See [contributing](CONTRIBUTING.md).
