---
name: video-pro
description: Handle professional video delivery — codecs, containers, compression, bitrate/CRF, frame rates, aspect ratios, loudness, masters/proxies and export QC. Use for export settings, format conversion, playback/size problems and platform delivery specs.
---
# Video Pro
Source: adapted from aicodedecode/awesome-muse-skills (MIT), reviewed 2026-12-28. Part of the Creator Video Stack.
- Container is the wrapper (MP4/MOV/MKV), codec is the compression (H.264/H.265/VP9/AV1). MP4+H.264 is the universal delivery combo; HEVC halves size but encodes slower and plays on fewer old devices — test on the target phone.
- Quality triangle: quality, file size, encoding time — pick two. Bitrate is the real control; constant quality (CRF ~18-23 H.264) beats fixed bitrate for most delivery. Reference: 1080p YouTube ~8-12 Mbps, 4K ~35-45 Mbps; upload slightly above platform target, not 50 Mbps into an 8 Mbps recompression.
- Know the delivery spec before exporting: platform, resolution, codec, max size, aspect ratio, frame rate, audio. Match timeline to delivery; avoid unnecessary frame-rate conversions (judder).
- Aspect ratios: 16:9 landscape, 9:16 Reels/Shorts/TikTok, 1:1 feed, 4:5 Instagram portrait. Reframe for other ratios, do not center-crop blindly.
- Masters and proxies: keep a high-quality master, edit heavy codecs (H.265/RAW/4K) with proxies, relink for export, never deliver the proxy or overwrite the only original.
- Audio: 48 kHz, AAC 192-320 kbps delivery, loudness ~-14 LUFS for YouTube/social, true peak -1 dBTP. Clipping audio is the fastest way to sound amateur.
- QC the export end to end on the target device: sync, dropped frames, aspect (no stretching/black bars unless intended), captions, file size. Verify duration and integrity after transfers.
