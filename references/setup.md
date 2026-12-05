# Setup and cost

Keep setup conversational. Inspect existing capabilities before installing anything. Run python scripts/framecut.py doctor to check Python and executable availability. Check disk space and source size. Test a short encode before selecting hardware acceleration. Availability on PATH does not prove codec support.

Python 3.10+ supports the format utility. Editing requires FFmpeg and FFprobe. Install only missing tools through normal OS package tools with the host's usual permissions. The creator should not need to edit JSON or write rendering commands.

Default to Deepgram timestamped transcription. Check only whether DEEPGRAM_API_KEY is configured. Never print it or ask for it in chat. Guide signup and private secret configuration when needed. Before the first upload, explain that audio is sent to Deepgram and obtain agreement. Reuse saved provider consent within its scope.

Deepgram advertises $200 free credit at https://deepgram.com/pricing as checked December 5, 2026. Offers can change. Estimate using current recorded-audio pricing, language/model, duration and enabled features. Explain agent usage separately. Keep optional paid add-ons off unless useful and authorized.

For one speaking track, extract mono working audio after checking that downmixing will not cancel speech or combine separate speakers incorrectly. Preserve originals. Keep provider JSON and normalized word timestamps. Cache by audio hash, model, language and options. Visual revisions do not need new transcription.

Use an installed Deepgram integration if available. Otherwise consult its official prerecorded-audio API documentation and use the documented API. Do not depend on a private skill or script. Check supported language. Transcribe the source and assembled speech within the agreed budget. Restrict expensive verification requests to uncertain regions. Never silently switch to ElevenLabs or another paid provider.

For local-only or another provider, honor that choice when timing output is sufficient. Explain download, hardware and accuracy implications. If unavailable, continue independent local inspection and ask for the missing capability.

Budget storage before rendering. Use bounded-memory passes, a short native-resolution sample and reusable intermediates. Preserve sources and delivered versions. Cleanup is separately authorized.
