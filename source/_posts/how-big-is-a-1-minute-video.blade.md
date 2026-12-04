---
featured_image: assets/img/uploads/how-big-is-a-1-minute-video-cover-674995-1200.jpeg
featured_thumbnail: assets/img/uploads/how-big-is-a-1-minute-video-cover-674995-600.jpeg
title: "How big is a 1-minute video? 4 formats at the same quality"
seo_description: "How big is a 1 minute video? 1080p took 42 MB in H.264 and 26 MB in AV1 at the same measured quality. 720p to 1440p in 4 formats, 243 encodes."
keyword: how big is a 1 minute video
author: Rishabh Pandey
show_meta: true
section: postContent
published: true
date: 2026-12-02
extends: _layouts.post
---

A minute of 1080p video at 24 frames per second took **42 MB** as H.264, the format nearly every device plays, at the quality FFmpeg's H.264 encoder gives by default. That's the average of three film scenes, and the scene alone moved it from **24 MB** (two people talking indoors) to **59 MB** (a robot fight full of smoke). At 720p the same minute averaged 22 MB, and at 1440p 70 MB.

At the *same* measured quality, the newer formats needed less: **30 MB** for HEVC, **36 MB** for VP9 and **26 MB** for AV1. That's 29%, 14% and 39% smaller than H.264, a smaller saving than the "half the size" figure often quoted for HEVC. Our defaults show how a gap that size can appear in a test: run each encoder at its own default setting and HEVC does come out 60% smaller, but at a measurably lower quality.

We encoded three lossless scenes 243 ways and scored every file against the original.

## How big is a 1 minute video, by format and resolution

Megabytes per minute of video, no sound, at the quality x264 reaches at its default setting (CRF 23). Each cell is the average of three scenes, with the lowest and highest scene in brackets.

| Resolution | H.264 | HEVC (H.265) | VP9 | AV1 |
|---|---|---|---|---|
| 720p | 21.7 (11.9–30.9) | 16.3 (8.1–22.2) | 19.0 (8.9–24.1) | 13.7 (5.7–20.9) |
| 1080p | 42.1 (24.0–59.1) | 30.0 (15.5–41.0) | 36.3 (18.7–45.5) | 25.8 (11.6–37.8) |
| 1440p | 69.5 (41.7–96.0) | 51.9 (28.5–69.1) | 61.6 (32.9–79.7) | 44.5 (23.5–59.2) |
| Saving vs H.264 at 1080p | – | 29% | 14% | 39% |

"Same quality" here means the same score on XPSNR, a perceptually weighted measure built into FFmpeg. We checked every result with a second metric, SSIM. It ranked the formats in the same order, AV1 first and H.264 last, but gave AV1 a bigger lead: 51% smaller than H.264 at 1080p instead of 39%. Read the AV1 saving as "somewhere between the two".

Two rules of thumb fall out of the table:

- **To turn a bitrate into a size:** every 1 Mbit/s is 7.5 MB per minute (1,000,000 bits × 60 seconds ÷ 8 bits per byte; MB here is a million bytes, as in all our tables).
- **Sound adds little:** AAC audio at 128 kbit/s is 0.96 MB a minute by the same sum, a few percent of a 1080p file.

## The default settings exaggerate HEVC's lead

Many comparisons, and many people compressing a video, leave the quality setting alone. So we also ran each encoder in FFmpeg with nothing but its name. At 1080p:

| Encoder, default setting | MB per minute | Quality (XPSNR, dB) |
|---|---|---|
| H.264 (x264, CRF 23) | 42.1 | 37.6 |
| VP9 (libvpx, CRF 32) | 31.7 | 37.3 |
| AV1 (SVT-AV1, CRF 35, preset 10) | 20.1 | 36.4 |
| HEVC (x265, CRF 28) | 16.7 | 35.9 |

HEVC's default file is 60% smaller than H.264's, but it scores 1.7 dB lower. To match H.264's quality it needs 30 MB, which makes the real saving 29%.

x265's own documentation gives 28 as its default rate factor, and FFmpeg passes it through unchanged. Defaults are each project's own trade-off, not a common quality level, so a "which format is smallest" test that keeps them partly measures how much quality each one gives up.

VP9's default comes closest to H.264's quality (0.3 dB lower) and is 25% smaller. The AV1 default is 52% smaller and 1.2 dB lower.

## What's in the frame matters as much as the format

In H.264 at 1080p, the indoor conversation needed 24 MB a minute, the canal street with trees and railings 43 MB, and the robot fight 59 MB: two and a half times from the calmest scene to the busiest. Switching format saved at most about half on XPSNR (52%, AV1 on the conversation); SSIM put that best case at 72%, so the scene and the format are each worth a factor of two or more.

The savings themselves depended on the scene (on XPSNR; SSIM gave AV1 39% to 77%):

- **AV1** saved 28% to 52% across the nine scene and resolution pairs, most on the quiet conversation.
- **HEVC** saved 17% to 35%, least on the street scene.
- **VP9** lost to H.264 on the street scene at every resolution on XPSNR, needing 5% to 12% *more* data for the same score; on the other two scenes it saved 21% to 25%. SSIM disagreed at the larger sizes: it had VP9 7% behind at 720p but 4% and 11% ahead at 1080p and 1440p, so on this scene the two metrics don't settle it. Fine, static detail such as leaves and iron railings is where VP9 did worst here.

Size also grows more slowly than the picture. 1080p has 2.25 times the pixels of 720p and needed 1.94 times the data in H.264; 1440p has 1.78 times the pixels of 1080p and needed 1.65 times. So don't scale a per-minute figure by the pixel count: it overestimates.

## How we measured

In December 2026 we took three 5-second scenes (120 frames each at 24 fps) from *Tears of Steel*, the Blender Foundation's 2012 live-action short, released under CC-BY 3.0. We used its graded 4K frames as uncompressed TIFF files, so no earlier compression could flatter any format.

It's camera footage with grain and visual effects, closer to what a phone records than an animated film would be.

- **Scenes:** an indoor conversation with little movement (frames 4561–4680), a man walking past a canal railing with trees behind (6241–6360), and a robot fight with smoke and a fast cut (11161–11280).
- **Masters:** each frame cropped to 16:9 from the film's wider frame, scaled to 1280 × 720, 1920 × 1080 and 2560 × 1440, and stored losslessly in 8-bit 4:2:0 colour.
- **Encoders:** FFmpeg 8.0.1 with x264 (core 165, preset medium), x265 4.1 (preset medium), libvpx 1.16.0 for VP9 (good quality, cpu-used 3) and SVT-AV1 2.3.0 (preset 6), each at five quality (CRF) steps; plus each one at its defaults; plus H.264 at the three bitrates our compressor uses. That's 243 files.
- **Scoring:** each file against its lossless master with FFmpeg's XPSNR (brightness channel only) and SSIM (all three colour channels), so part of the gap between them may come from colour. Sizes are the video data alone, multiplied by 12 for a minute. A format's size at H.264's score is interpolated between its two nearest quality steps.

The scripts and all 243 rows are in [our editorial folder](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/how-big-is-a-1-minute-video): `prepare.sh` builds the masters, `bench.py` encodes and scores, `analyze.py` makes the tables.

The limits, so you can judge the numbers:

- **24 fps, not 30 or 60.** Phones usually record at 30 fps or more ([Apple's iPhone guide](https://support.apple.com/guide/iphone/change-video-recording-settings-iphc1827d32f/ios) lists 30 and 60 fps settings). More frames per second need more data, though less than in proportion, because neighbouring frames are more alike.
- **No 4K UHD.** The film's 4K frame is 1,714 lines tall once cropped to 16:9, so 3840 × 2160 would have meant upscaling. We stopped at 1440p.
- **Not VMAF.** We had planned to match quality on VMAF, Netflix's metric, but the FFmpeg build on our server lacks it, so we used the two metrics FFmpeg has built in. That's why we report both.
- **Encoder speed is rough.** The runs shared a busy six-core server. Only the order is worth quoting: per 5-second 1080p clip at the middle of each quality range (x264 CRF 26, x265 CRF 28, VP9 and AV1 CRF 36), x264 took about 11 seconds, SVT-AV1 18, x265 25 and VP9 30.

## Which format to use for a smaller file

- **To send or upload anywhere:** H.264 in an MP4 file. Every phone, browser and editing app plays it. Apple's iPhones record it when the camera format is set to "Most Compatible".
- **For your own storage on Apple devices:** HEVC. It's what iPhones record under "High Efficiency", which Apple says uses less space. On our scenes, less meant 25% to 29% at equal quality. HEVC is covered by patents, and Apple itself calls H.264 the more broadly compatible choice, so convert before you share outside Apple's devices.
- **For the smallest file that still plays widely:** AV1. Every major browser supports it, with Safari limited to devices that have a hardware decoder (MDN). Android requires an AV1 encoder on every phone from Android 14. It's royalty-free, as VP9 is, but slower to encode than H.264: in our run SVT-AV1 took about 18 seconds per 1080p clip to x264's 11, though it beat x265 and VP9.
- **Fastest win of all:** cut what you don't need. Size is bitrate times length, so trimming 20 seconds off a minute saves a third, more than switching from H.264 to HEVC.

Our [video compressor](/tools/files/video-compressor/) runs in your browser using its built-in H.264 or VP9 encoder. It picks a bitrate from the picture size and a quality preset.

Encoded with x264 at those bitrates on our scenes, a 1080p minute came to 17 MB on "Small file" and 33 MB on "Medium", both below H.264's default quality (34.0 and 36.7 dB against 37.6). That's x264's best case; a browser's real-time encoder will score lower at the same size. The preset sets a bitrate, not a quality, so a calm scene comes out cleaner than a busy one.

If you need a file under a size limit, set the target size in the compressor and it works out the bitrate for you. The [video trimmer](/tools/files/video-trimmer/) cuts the ends without re-encoding where it can, [mute video](/tools/files/mute-video/) drops the sound, and the [video converter](/tools/files/video-converter/) changes the format. For still images, our [WebP and AVIF test on a real site](/articles/webp-avif-real-site-lcp) measured the same kind of trade-off.

## Sources

- Our measurement: [prepare.sh, bench.py, analyze.py and results.csv](https://github.com/rishpandey/buffermint-landing-blog/tree/main/editorial/how-big-is-a-1-minute-video) (FFmpeg 8.0.1, x264 core 165, x265 4.1, libvpx 1.16.0, SVT-AV1 2.3.0; run December 2026).
- Blender Foundation, *Tears of Steel* (2012), CC-BY 3.0: [frames and licence on Xiph.Org's media server](https://media.xiph.org/tearsofsteel/README.txt).
- FFmpeg, [filter documentation: xpsnr and ssim](https://ffmpeg.org/ffmpeg-filters.html#xpsnr), and the authors' page for Helmrich et al., [A study of XPSNR for video compression with different resolutions and bit depths](http://www.ecodis.de/xpsnr.htm) (ITU Journal: ICT Discoveries, 2020).
- x265 project, [command line options](https://x265.readthedocs.io/en/master/cli.html) (default rate factor 28, preset medium).
- Mozilla, MDN, [Web video codec guide](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs) (browser support, compression claims and licensing for AV1, HEVC, VP9 and AVC).
- Apple, [Using HEIF or HEVC media on Apple devices](https://support.apple.com/en-us/116944) ("High Efficiency" and "Most Compatible").
- Apple, [Change video recording settings on iPhone](https://support.apple.com/guide/iphone/change-video-recording-settings-iphc1827d32f/ios) (30 and 60 fps recording).
- Android Developers, [Supported media formats](https://developer.android.com/media/platform/supported-formats) (AV1 encoder mandatory from Android 14).
