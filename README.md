# Framecut

Your video editing format, remembered.

Bring a phone recording or separate camera and microphone files. Choose a format, refine it with your agent, and keep your videos feeling like they have the same editor.

**Public preview.** The skill and versioned format library are available. Fresh-machine end-to-end editing has not yet been verified. The original image-change sound is awaiting redistribution clearance.

[Watch Elson Classic in a published video](https://www.youtube.com/watch?v=aICyhr8NDG0). This demonstrates the reference treatment. The public package has not yet reproduced it in a fresh acceptance run.

## Start

Tell your agent to install Framecut from this repository. The installation command is

    npx skills add justelson/framecut --skill framecut

Then say “Framecut, let's edit my video.”

Choose Elson Classic, bring your established format, browse the [format library](formats/README.md), learn from another creator's videos, or make something new. Customize any format in conversation. Private styles stay local unless you ask to publish them.

You need an AI agent that can access local files and run media tools. The agent handles dependency checks and editing commands. FFmpeg performs local rendering. Deepgram is the suggested transcription provider. It currently advertises $200 in free signup credits, checked December 5, 2026. Check [current terms and prices](https://deepgram.com/pricing). Your agent subscription or API usage is separate.

## Consistent editing

After you approve a style sample, Framecut saves a versioned local snapshot. New topics and upstream updates do not silently change your format. One-video instructions stay with that video. Permanent changes create a new approved version.

The agent inspects actual audio waveforms to trim unwanted silence and protect word endings. It checks storytelling continuity, synchronization, readable captions and the finished export. It works with short and long recordings.

## Formats

The [library](formats/README.md) is a free Git-backed catalog. Formats contain editorial guidance, settings, reference evidence and optional permitted assets. Demos link to existing video hosts. Contributions use pull requests. There is no backend or paid marketplace.

The first format is Elson Classic. The bundled utility validates the catalog, snapshots a format and checks snapshot integrity. See [contributing](CONTRIBUTING.md).
