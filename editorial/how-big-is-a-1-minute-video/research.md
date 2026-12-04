# Research: how big is a 1-minute video (topic 53)

## Bar
- **Someone cares:** yes. Content studio (`keywords.json`, run 2026-12-05): "how big is a 1 minute video" band high, score 100, on Google and Bing (13 lists, best rank 1); "how big is a 1 minute video file" (65), "how big is a 1 minute 4k video" (62), "how big is a 10 minute video" (61) all high on Google. The plan's Appendix D has "best video format for small file size" high, score 100, on both engines.
- **Evergreen:** yes. H.264, HEVC, VP9 and AV1 are frozen standards; what changes is encoder speed and which devices record what, kept to one short section.
- **Our own research:** yes. 3 lossless scenes × 3 resolutions encoded with 4 encoders on CRF ladders, plus each encoder's defaults and our compressor's bitrates, every file scored against the lossless master with two open metrics (FFmpeg's XPSNR and SSIM). Scripts and every row in this folder.
- **Something new:** the MB per minute each codec needs for the *same* measured quality, on stated footage, plus what each encoder's default setting gives. Ranking pages give a single per-minute number from one camera or a bitrate table, and codec savings as one vendor percentage.

## Method
- **Footage:** *Tears of Steel* (Blender Foundation, 2012, CC-BY 3.0; licence in https://media.xiph.org/tearsofsteel/README.txt), the graded 4K TIFF frames (4096 × 1714, 16-bit RGB) from media.xiph.org: live-action camera footage with VFX, so it has real grain and texture, unlike animation. Three 5-second scenes (120 frames each, 24 fps): **dialogue** (frames 4561–4680, two interiors, little motion), **street** (6241–6360, a man walking by a canal railing, trees, fine detail), **action** (11161–11280, robots, smoke, a fast cut to a close-up).
- **Masters:** centre crop to 16:9 (3048 × 1714), scaled with lanczos to 1280 × 720, 1920 × 1080 and 2560 × 1440, 8-bit 4:2:0 BT.709, stored lossless as FFV1 (`prepare.sh`). True 4K UHD (3840 × 2160) can't be made from a 1714-line source without upscaling, so 1440p is the top tier we measured.
- **Encoders:** FFmpeg 8.0.1 (Ubuntu build) with x264 core 165 (preset medium), x265 4.1 (preset medium), libvpx 1.16.0 VP9 (good, cpu-used 3, row-mt), SVT-AV1 2.3.0 (preset 6). Five CRF steps each; also each encoder with no options at all ("defaults": x264 CRF 23, x265 CRF 28, VP9 CRF 32, SVT-AV1 CRF 35 at preset 10, read from the encoders' own logs on 2026-12-05); also x264 two-pass at the bitrates our video compressor asks the browser for (width × height × 30 × 0.035 / 0.07 / 0.12 bits per second, `buffermint-tools/src/files/video-converter.html`).
- **Scoring:** every encode against its lossless master with FFmpeg's `xpsnr` (luma, dB) and `ssim` (all planes), frames aligned by index (`bench.py`). Size = sum of the video packet sizes (no audio, no container overhead), × 12 for a minute.
- **"Same quality":** the score x264 reaches at CRF 23, FFmpeg's default for H.264, on the same scene and resolution. Each other codec's size at that score is interpolated between its two ladder points around it, log size against score (`analyze.py`, tested by `test_analyze.py`). A minute = 20 s of each scene, so a minute's size is the mean of the three scenes.
- **Why not VMAF:** the plan said VMAF 93. The distro FFmpeg is built without libvmaf, and running a downloaded VMAF binary wasn't allowed in this lane, so we used the two metrics built into FFmpeg. XPSNR is a perceptually weighted PSNR from Fraunhofer HHI (FFmpeg docs; Helmrich et al., ITU Journal 2020).
- **Run:** on the BufferMint VPS (6 cores), 2026-12-05, through `bin/heavy`. Data: `results.csv`; tables: `summary.txt`.

## Question
- **Reader:** someone with a phone video or screen recording who wants to know how much space a minute takes (storage, upload limits, sending it), and which format to pick to make it smaller without it looking worse.
- **Keyword:** `how big is a 1 minute video` (Content studio: band high, score 100, Google and Bing). Related: `how big is a 1 minute video file`, `how big is a 1 minute 4k video`, `how big is a 10 minute video` (high, Google). Autosuggest shows people search these phrases; it gives no monthly volume, so none is claimed.
- **Intent:** a number, then a choice of format.

## Sources
- https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs (Mozilla, MDN): AV1 compresses better than VP9 and HEVC and up to about 50% better than AVC (their claim); AV1 in all browsers, Safari only with a hardware decoder; HEVC "theoretically" half of AVC's size; AV1 and VP9 royalty-free, AVC and HEVC patented. These are the vendor-style claims we test.
- https://developer.android.com/media/platform/supported-formats (Google, Android Developers): AV1 encoder and decoder mandatory from Android 14; HEVC listed with a decoder only in the platform table (encoders are device-dependent); recommended H.264 720p30 at 2 Mbps.
- https://support.apple.com/en-us/116944 (Apple): Settings > Camera > Formats; "Most Compatible" records H.264, High Efficiency records HEVC; HEVC capture from iPhone 7 on iOS 11; HEVC "use less storage space" (no percentage given).
- https://x265.readthedocs.io/en/master/cli.html (x265 project, MulticoreWare): CRF is the default rate control; default rate factor 28; default preset medium.
- https://ffmpeg.org/ffmpeg-filters.html#xpsnr (FFmpeg): XPSNR is a low-complexity, psychovisually motivated measure in the same range as PSNR that better reflects human impressions of coding quality; papers by Helmrich et al. (ICASSP 2020; ITU Journal ICT Discoveries vol. 3 no. 1, 2020).
- https://media.xiph.org/tearsofsteel/README.txt (Xiph.Org): Tears of Steel data, CC-BY 3.0, Blender Foundation, Mango project 2012.

## Disagreements
- MDN says HEVC can "theoretically" halve AVC's size; x265 and Apple make no number claim. Our run tests it on real footage at equal measured quality.
- MDN puts AV1 ahead of HEVC and VP9; it gives no number for AV1 vs HEVC. Our run gives one for these encoders and speeds.
- Per-minute sizes quoted around the web are from one phone at one setting; phones record at a fixed high bitrate, so they don't tell you what the same minute needs.

## New angle
At the same measured quality, a minute of 1080p took 42 MB in H.264, 30 MB in HEVC, 36 MB in VP9 and 26 MB in AV1 (mean of 3 scenes, XPSNR-matched; the scene alone moved H.264 from 24 to 59 MB). Running each encoder at its own defaults makes HEVC look 60% smaller than H.264, but half of that is a quietly lower quality: at equal quality the saving is 29%, and VP9 lost to H.264 outright on the most detailed scene.

## Outline
1. **Answer first:** MB per minute at 720p/1080p/1440p, H.264 at FFmpeg's default quality, with the scene range; the 7.5 MB per Mbps rule to read any file.
2. **Table: the same quality in four formats** (XPSNR-matched), savings vs H.264, and the SSIM cross-check (agrees on order, gives AV1 more).
3. **Defaults lie:** each encoder with no options; x265's default is 60% smaller but lower quality; why "HEVC halves the size" comes from this.
4. **What the content does:** dialogue vs street vs action; VP9 losing on fine detail; size grows slower than pixel count.
5. **How we measured:** footage, masters, encoders and versions, metrics, interpolation, limits (24 fps, no 4K UHD, no VMAF, one machine under load so speeds are rough).
6. **Which format to pick:** compatibility (Apple, Android, MDN) vs size; our compressor's presets measured; audio adds ~1 MB/min at 128 kbps.
7. **Sources.**
