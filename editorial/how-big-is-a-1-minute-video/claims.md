# Claims: how big is a 1-minute video

`ours:` rows come from `results.csv` through `analyze.py` (`summary.txt`); rerun `python3 analyze.py` in this folder to check them.

| # | Claim (as written in the post) | Source | What the source says |
|---|---|---|---|
| 1 | A 1080p minute at 24 fps took 42 MB as H.264 at x264's default quality, average of three scenes | ours: summary.txt, "Each encoder at its own defaults" and "H.264 CRF ladder" (1080p CRF 23: 42.1) | 42.1 MB/min, mean of dialogue 23.99, street 43.31, action 59.13 |
| 2 | Scene alone moved it from 24 MB (conversation) to 59 MB (robot fight) | ours: results.csv, h264 crf 23 1080p rows | 23.99 and 59.13 |
| 3 | 720p averaged 22 MB, 1440p 70 MB | ours: summary.txt H.264 CRF ladder | 21.7 and 69.5 |
| 4 | Same quality: 30 MB HEVC, 36 MB VP9, 26 MB AV1; 29%, 14%, 39% smaller | ours: summary.txt, matched on xpsnr, 1080p row | 30.0, 36.3, 25.8; hevc 29%, vp9 14%, av1 39% |
| 5 | "Half the size" figure often quoted for HEVC | https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs | "Theoretically, HEVC can achieve compressed file sizes half that of AVC but with comparable image quality." |
| 6 | At defaults HEVC comes out 60% smaller, at lower quality (the post says this shows how a gap that size can appear in a test, not that it is the figure's origin) | ours: summary.txt defaults 1080p | x264 42.1 MB XPSNR 37.56; x265 16.7 MB XPSNR 35.91; 1 − 16.7/42.1 = 60% |
| 7 | 243 encodes | ours: results.csv | 243 data rows (180 CRF ladder, 36 defaults, 27 compressor bitrates) |
| 8 | Full table of MB/min per resolution and codec with min–max | ours: summary.txt, matched on xpsnr | the table cells as printed |
| 9 | XPSNR is a perceptually weighted measure built into FFmpeg | https://ffmpeg.org/ffmpeg-filters.html#xpsnr | "eXtended Perceptually weighted peak Signal-to-Noise Ratio"; "psychovisually motivated" |
| 10 | SSIM ranked the same order; AV1 51% smaller at 1080p instead of 39% | ours: summary.txt matched on ssim, 1080p | hevc 28%, vp9 23%, av1 51% (order av1, hevc, vp9, h264 as on xpsnr) |
| 11 | 1 Mbit/s = 7.5 MB per minute | ours: calculation | 1,000,000 × 60 / 8 = 7,500,000 bytes |
| 12 | AAC at 128 kbit/s is 0.96 MB a minute | ours: calculation | 128,000 × 60 / 8 = 960,000 bytes |
| 13 | Default table: x264 CRF 23 42.1/37.6; VP9 CRF 32 31.7/37.3; SVT-AV1 CRF 35 preset 10 20.1/36.4; x265 CRF 28 16.7/35.9 | ours: summary.txt defaults 1080p; default CRFs read from encoder logs 2026-12-05 (research.md, Method) | x264 SEI "crf=23.0"; x265 SEI "crf=28.0"; libvpx "using default CRF of 32"; SVT "preset 10", "CRF / 35" |
| 14 | HEVC default scores 1.7 dB lower; needs 30 MB to match; real saving 29% | ours: summary.txt | 37.56 − 35.91 = 1.65; 30.0 MB; 29% |
| 15 | x265's documentation gives 28 as its default rate factor | https://x265.readthedocs.io/en/master/cli.html | "Default rate factor is 28.0." |
| 16 | VP9 default 0.3 dB lower and 25% smaller | ours: summary.txt | 37.56 − 37.30 = 0.26; 1 − 31.7/42.1 = 24.7% |
| 17 | AV1 default 52% smaller and 1.2 dB lower | ours: summary.txt | 1 − 20.1/42.1 = 52%; 37.56 − 36.39 = 1.17 |
| 18 | H.264 1080p: conversation 24, street 43, fight 59 MB; two and a half times | ours: results.csv | 23.99, 43.31, 59.13; 59.13/23.99 = 2.46 |
| 19 | Switching format saved at most about half on XPSNR (52%, AV1 on the conversation); SSIM put that best case at 72% | ours: summary.txt per-scene savings (xpsnr) | max av1 52% (720p and 1080p dialogue) on xpsnr; 1080p dialogue av1 72% on ssim |
| 20 | AV1 saved 28–52% across nine pairs, most on the conversation | ours: summary.txt per scene (xpsnr) | min 28% (1440p street), max 52% (dialogue) |
| 21 | HEVC saved 17–35%, least on the street scene (XPSNR); SSIM gave AV1 39–77% | ours: summary.txt per scene (xpsnr) | min 17% (720p street), max 35% (1080p dialogue); ssim per scene av1 min 39% (720p action), max 77% (1440p dialogue) |
| 22 | VP9 lost on the street scene at every resolution on XPSNR, 5–12% more; 21–25% saved on the other two | ours: summary.txt per scene (xpsnr) | street −7%, −5%, −12%; others 21–25% |
| 23 | SSIM had VP9 7% behind at 720p but 4% and 11% ahead at 1080p and 1440p on the street scene | ours: summary.txt per scene (ssim) | street 720p −7%, 1080p 4%, 1440p 11% |
| 24 | 1080p has 2.25× the pixels of 720p and needed 1.94× the data; 1440p 1.78× and 1.65× | ours: calculation from summary.txt H.264 CRF 23 | 2,073,600/921,600 = 2.25; 42.1/21.7 = 1.94; 3,686,400/2,073,600 = 1.78; 69.5/42.1 = 1.65 |
| 25 | Tears of Steel, Blender Foundation, 2012, CC-BY 3.0, live action | https://media.xiph.org/tearsofsteel/README.txt | "(CC) Blender Foundation"; "Creative Commons Attribution 3.0 license"; "Mango Blender Open Movie Project from 2012"; "compositing computer generated elements with live action video" |
| 26 | Graded 4K frames as uncompressed TIFF | https://media.xiph.org/tearsofsteel/tearsofsteel-4k-tiff/ | graded_edit_NNNNN.tif files, 4096 × 1714, rgb48le (ffprobe) |
| 27 | Scene frame ranges 4561–4680, 6241–6360, 11161–11280 | ours: prepare.sh | START values, N=120 |
| 28 | Crop to 16:9, 1280×720, 1920×1080, 2560×1440, lossless 8-bit 4:2:0 | ours: prepare.sh | crop=3048:1714, scale, yuv420p, FFV1 |
| 29 | FFmpeg 8.0.1, x264 core 165 medium, x265 4.1 medium, libvpx 1.16.0 good cpu-used 3, SVT-AV1 2.3.0 preset 6, five CRF steps | ours: bench.py; `ffmpeg -version`, dpkg, SVT log | versions as listed |
| 30 | Sizes are video only, × 12 for a minute; interpolated between two nearest steps | ours: bench.py, analyze.py | mb_per_min = bytes × 60 / 5; size_at() |
| 31 | 4K frame is 1,714 lines once cropped to 16:9 | ours: ffprobe of graded_edit_05000.tif | 4096 × 1714 |
| 32 | FFmpeg build on our server lacks VMAF | ours: `ffmpeg -filters` shows no libvmaf (only vmafmotion) | – |
| 33 | Per 5-s 1080p clip at each ladder midpoint (x264 CRF 26, x265 28, VP9/AV1 36): x264 ~11 s, SVT-AV1 18, x265 25, VP9 30 | ours: summary.txt encode time 1080p | 11, 18, 25, 30 s |
| 34 | iPhones record H.264 under "Most Compatible", HEVC under "High Efficiency", which uses less space | https://support.apple.com/en-us/116944 | "Most Compatible": new videos use JPEG or H.264; HEIF/HEVC "use less storage space" |
| 35 | Apple calls H.264 the more broadly compatible choice | https://support.apple.com/en-us/116944 | JPEG/H.264 described as more broadly compatible with other devices and operating systems |
| 36 | HEVC is covered by patents; AV1 and VP9 royalty-free | https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs | "HEVC is a proprietary format and is covered by a number of patents"; AV1 "fully royalty-free"; VP9 "entirely open and royalty-free" |
| 37 | AV1 in every major browser, Safari only with a hardware decoder | https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs | "AV1 is supported in all browsers, but support in Safari is limited to devices that feature a hardware decoder." |
| 38 | Android requires an AV1 encoder from Android 14 | https://developer.android.com/media/platform/supported-formats | AV1: "Encoder and decoder are mandatory beginning with Android 14." |
| 39 | Trimming 20 s off a minute saves a third | ours: calculation | 20/60 |
| 40 | Our compressor uses the browser's H.264 or VP9 encoder and picks a bitrate from picture size and preset | ours: buffermint-tools/src/files/video-converter.html lines 74–77 (W × H × fps‖30 × bpp) and the MP4/WebM formats | bpp high 0.12, medium 0.07, low 0.035 |
| 41 | x264 at those bitrates: 1080p 17 MB "Small file", 33 MB "Medium", XPSNR 34.0 and 36.7 vs 37.6 | ours: summary.txt compressor rows 1080p | 17.1 MB 33.98; 33.4 MB 36.70; CRF 23 37.56 |
| 42 | Compressor has a target size option | ours: video-converter.html line 16 ("Target size (MB, optional)") | – |
| 43 | Trimmer cuts the ends without re-encoding where it can | ours: buffermint-tools/src/files/_tools.json video-trimmer about | "copied without re-encoding" at High quality, same format |
| 44 | XPSNR paper: Helmrich et al., ITU Journal ICT Discoveries, 2020 | http://www.ecodis.de/xpsnr.htm | authors' page: paper "accepted for publication in the ITU Journal: ICT Discoveries" (March 2020); FFmpeg docs cite vol. 3, no. 1, May 2020 |
| 45 | H.264 is the format nearly every device plays | https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs | "AVC is broadly compatible and many platforms support hardware encoding and decoding of AVC media" |
| 46 | Phones usually record at 30 fps or more | https://support.apple.com/guide/iphone/change-video-recording-settings-iphc1827d32f/ios | added by the review: Cinematic "set to record at 1080 HD at 30 fps", options "4K at 60 fps or 1080 HD at 60 fps" |
| 47 | HEVC on our scenes: 25% to 29% less at equal quality | ours: summary.txt matched on xpsnr, saving column | hevc 25% (720p), 29% (1080p), 25% (1440p) |
| 48 | AV1 slower to encode than H.264: about 18 s vs 11 s per 1080p clip, but faster than x265 and VP9 | ours: summary.txt encode time 1080p | x264 11 s, SVT-AV1 18 s, x265 25 s, VP9 30 s |
| 49 | XPSNR scored on the brightness channel only, SSIM on all three colour channels | ours: bench.py score() (XPSNR y, SSIM All) | added by the review |
| 50 | Scene and format are each worth a factor of two or more | ours: summary.txt and results.csv | scene 59.13/23.99 = 2.46×; best format saving 52% xpsnr (2.08×), 72% ssim (3.6×) |
