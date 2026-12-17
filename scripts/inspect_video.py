#!/usr/bin/env python3
"""
Vidframe Video Diagnostic Inspector (inspect_video.py)
Extracts objective visual contact sheets (with burned-in timestamps),
container aspect-ratio & multi-frame black-bar framing candidates,
close-up ROI grids, audio tracks, and exact speech/sound timing intervals
using ffprobe/ffmpeg.
"""

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

STANDARD_ASPECTS = {
    "9:16": 9.0 / 16.0,
    "16:9": 16.0 / 9.0,
    "3:4": 3.0 / 4.0,
    "4:3": 4.0 / 3.0,
    "2:3": 2.0 / 3.0,
    "3:2": 3.0 / 2.0,
    "1:1": 1.0,
}


def _configure_stdio() -> None:
    """Ensure UTF-8 stdout/stderr on Windows consoles without failing on restricted streams."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def run_cmd(cmd, capture=True):
    proc = subprocess.run(
        cmd,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return proc


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def find_drawtext_font() -> Path | None:
    """Locate a readable font file across Windows, macOS, and Linux so drawtext never relies on fontconfig."""
    windir = Path(os.environ.get("WINDIR", r"C:\Windows"))
    candidates = [
        windir / "Fonts" / "consola.ttf",
        windir / "Fonts" / "arial.ttf",
        windir / "Fonts" / "segoeui.ttf",
        Path("/System/Library/Fonts/Menlo.ttc"),
        Path("/System/Library/Fonts/Helvetica.ttc"),
        Path("/Library/Fonts/Arial.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"),
    ]
    for p in candidates:
        try:
            if p.is_file():
                return p
        except OSError:
            continue
    return None


def _escape_ffmpeg_fontfile(font_path: Path) -> str:
    return font_path.as_posix().replace(":", "\\:").replace("'", "\\'")


def probe_media(video_path: Path) -> dict:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(video_path),
    ]
    proc = run_cmd(cmd)
    if proc.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {proc.stderr.strip()}")
    data = json.loads(proc.stdout)

    v_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    if not v_stream:
        raise RuntimeError("No video stream found in file.")

    fps_raw = v_stream.get("r_frame_rate", "0/1")
    num, den = (fps_raw.split("/") + ["1"])[:2]
    fps = float(num) / float(den) if float(den) else 0.0
    duration = float(data.get("format", {}).get("duration") or v_stream.get("duration") or 0.0)

    return {
        "file": str(video_path),
        "sha256": sha256_file(video_path),
        "width": int(v_stream.get("width", 0)),
        "height": int(v_stream.get("height", 0)),
        "fps": round(fps, 3),
        "duration_sec": round(duration, 3),
        "est_frames": int(round(duration * fps)),
        "video_codec": v_stream.get("codec_name", ""),
        "has_audio": a_stream is not None,
        "audio_codec": a_stream.get("codec_name", "") if a_stream else None,
        "audio_sample_rate": int(a_stream.get("sample_rate", 0)) if a_stream else None,
    }


def analyze_framing(video_path: Path, width: int, height: int, duration: float) -> dict:
    """Measure container aspect ratio risks and multi-frame cropdetect black-bar candidates."""
    aspect_ratio = round(width / height, 4) if height > 0 else 0.0
    nearest_standard = (
        min(STANDARD_ASPECTS, key=lambda k: abs(aspect_ratio - STANDARD_ASPECTS[k]))
        if aspect_ratio > 0
        else "unknown"
    )

    aspect_risk_flags: list[str] = []
    if width > 0 and height > 0 and width < height and abs(aspect_ratio - (9.0 / 16.0)) > 0.02:
        aspect_risk_flags.append("NON_NATIVE_9_16_ASPECT")
        if 0.62 <= aspect_ratio <= 0.75:
            aspect_risk_flags.append("NEAR_2_3_STRETCH_RISK")

    sample_fps = max(1.0, min(4.0, 20.0 / max(duration, 0.5)))
    proc = run_cmd(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostats",
            "-i",
            str(video_path),
            "-vf",
            f"fps={sample_fps:.2f},cropdetect=limit=16:round=2:reset=0",
            "-f",
            "null",
            "-",
        ]
    )

    matches = re.findall(r"crop=(-?\d+):(-?\d+):(-?\d+):(-?\d+)", proc.stderr or "")
    detected_crop: str | None = None
    margins: dict[str, int] | None = None
    bar_area_ratio = 0.0
    letterbox_candidate = False
    bar_orientation = "none"

    if matches and width > 0 and height > 0:
        cw, ch, cx, cy = (int(v) for v in matches[-1])
        if cw <= 0 or ch <= 0:
            aspect_risk_flags.append("ALL_BLACK_CLIP")
            bar_area_ratio = 1.0
            letterbox_candidate = True
            bar_orientation = "all_black"
        else:
            detected_crop = f"{cw}:{ch}:{cx}:{cy}"
            left = max(0, cx)
            top = max(0, cy)
            right = max(0, width - cx - cw)
            bottom = max(0, height - cy - ch)
            margins = {"left": left, "right": right, "top": top, "bottom": bottom}
            bar_area_ratio = round(max(0.0, 1.0 - (cw * ch) / (width * height)), 4)
            has_v_bars = (top + bottom) / height >= 0.03
            has_h_bars = (left + right) / width >= 0.03
            letterbox_candidate = bool(has_v_bars or has_h_bars)
            if has_v_bars and has_h_bars:
                bar_orientation = "both"
            elif has_v_bars:
                bar_orientation = "top_bottom"
            elif has_h_bars:
                bar_orientation = "left_right"

    return {
        "width": width,
        "height": height,
        "aspect_ratio": aspect_ratio,
        "nearest_standard": nearest_standard,
        "aspect_risk_flags": aspect_risk_flags,
        "sample_fps": round(sample_fps, 2),
        "detected_crop": detected_crop,
        "margins": margins,
        "bar_area_ratio": bar_area_ratio,
        "letterbox_candidate": letterbox_candidate,
        "bar_orientation": bar_orientation,
        "note": "Objective framing/border candidate only; verify visually on dark or low-key scenes.",
    }


def compute_crop(width: int, height: int, preset: str, custom_crop: str | None) -> str | None:
    if custom_crop:
        parts = custom_crop.split(":")
        if len(parts) != 4:
            raise ValueError("--crop must be formatted as W:H:X:Y (pixels)")
        return custom_crop
    if preset == "none":
        return None
    if preset == "lips":
        cw = int(round(width * 0.56))
        ch = int(round(height * 0.22))
        cx = int(round(width * 0.22))
        cy = int(round(height * 0.24))
    elif preset == "face":
        cw = int(round(width * 0.65))
        ch = int(round(height * 0.38))
        cx = int(round(width * 0.175))
        cy = int(round(height * 0.14))
    elif preset == "center":
        cw = int(round(width * 0.60))
        ch = int(round(height * 0.50))
        cx = int(round(width * 0.20))
        cy = int(round(height * 0.25))
    else:
        raise ValueError(f"Unknown preset: {preset}")
    return f"{cw}:{ch}:{cx}:{cy}"


def _run_contact_sheet_ffmpeg(
    video_path: Path,
    out_img: Path,
    fps: float,
    cols: int,
    rows: int,
    scale_w: int,
    crop: str | None,
    drawtext_filter: str | None,
):
    filters = [f"fps={fps}"]
    if crop:
        filters.append(f"crop={crop}")
    filters.append(f"scale={scale_w}:-1")
    if drawtext_filter:
        filters.append(drawtext_filter)
    filters.append(f"tile={cols}x{rows}")
    vf = ",".join(filters)

    return run_cmd(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(video_path),
            "-vf",
            vf,
            "-frames:v",
            "1",
            str(out_img),
        ]
    )


def build_contact_sheet(
    video_path: Path,
    out_img: Path,
    fps: float,
    duration: float,
    cols: int,
    scale_w: int,
    crop: str | None = None,
    burn_timestamps: bool = True,
) -> tuple[int, int, bool]:
    total_frames = max(1, int(math.ceil(duration * fps)) + 1)
    rows = max(1, int(math.ceil(total_frames / cols)))

    drawtext_filter = None
    if burn_timestamps:
        font_path = find_drawtext_font()
        if font_path is None:
            print(
                f"[WARN] No readable system font found for drawtext; generating {out_img.name} without timestamps.",
                file=sys.stderr,
            )
        else:
            escaped_font = _escape_ffmpeg_fontfile(font_path)
            drawtext_filter = (
                f"drawtext=fontfile='{escaped_font}':"
                r"text='%{eif\:floor(t+0.005)\:d}.%{eif\:mod(floor((t+0.005)*100)\,100)\:d\:2}s':"
                "x=4:y=4:fontsize=16:fontcolor=white:box=1:boxcolor=black@0.65:boxborderw=3"
            )

    proc = _run_contact_sheet_ffmpeg(
        video_path, out_img, fps, cols, rows, scale_w, crop, drawtext_filter
    )
    if proc.returncode == 0:
        return cols, rows, drawtext_filter is not None

    if drawtext_filter is not None:
        print(
            f"[WARN] ffmpeg drawtext failed for {out_img.name} ({proc.stderr.strip()[:200]}); retrying without timestamps.",
            file=sys.stderr,
        )
        fallback_proc = _run_contact_sheet_ffmpeg(
            video_path, out_img, fps, cols, rows, scale_w, crop, None
        )
        if fallback_proc.returncode == 0:
            return cols, rows, False
        raise RuntimeError(
            f"ffmpeg contact sheet failed ({out_img.name}): {fallback_proc.stderr.strip()}"
        )

    raise RuntimeError(f"ffmpeg contact sheet failed ({out_img.name}): {proc.stderr.strip()}")


def analyze_audio(
    video_path: Path,
    out_dir: Path,
    duration: float,
    noise_db: float,
    min_silence: float,
) -> dict:
    mp3_path = out_dir / "audio.mp3"
    proc = run_cmd(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(video_path),
            "-vn",
            "-acodec",
            "libmp3lame",
            "-q:a",
            "2",
            str(mp3_path),
        ]
    )
    if proc.returncode != 0:
        raise RuntimeError(f"Audio extraction failed: {proc.stderr.strip()}")

    # Detect silence intervals to derive active sound/speech segments
    sd_proc = run_cmd(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostats",
            "-i",
            str(video_path),
            "-af",
            f"silencedetect=noise={noise_db}dB:d={min_silence}",
            "-f",
            "null",
            "-",
        ]
    )
    silences = []
    cur_start = None
    for line in (sd_proc.stderr or "").splitlines():
        m_start = re.search(r"silence_start:\s*([0-9.]+)", line)
        m_end = re.search(r"silence_end:\s*([0-9.]+)", line)
        if m_start:
            cur_start = float(m_start.group(1))
        elif m_end:
            end_val = float(m_end.group(1))
            s_val = cur_start if cur_start is not None else 0.0
            silences.append((s_val, end_val))
            cur_start = None
    if cur_start is not None:
        silences.append((cur_start, duration))

    # Invert silences to active intervals
    active = []
    cursor = 0.0
    for s_start, s_end in sorted(silences):
        if s_start - cursor > 0.03:
            active.append((round(cursor, 3), round(s_start, 3), round(s_start - cursor, 3)))
        cursor = max(cursor, s_end)
    if duration - cursor > 0.03:
        active.append((round(cursor, 3), round(duration, 3), round(duration - cursor, 3)))

    # 0.1s bucket RMS profile
    rms_proc = run_cmd(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(video_path),
            "-af",
            "astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-",
            "-f",
            "null",
            "-",
        ]
    )
    buckets: dict[int, list[float]] = {}
    cur_t = 0.0
    for line in (rms_proc.stdout or "").splitlines():
        m_t = re.search(r"pts_time:([0-9.]+)", line)
        if m_t:
            cur_t = float(m_t.group(1))
        m_rms = re.search(r"RMS_level=(-?inf|-?nan|[+-]?\d+(?:\.\d+)?)", line, re.IGNORECASE)
        if m_rms:
            val_str = m_rms.group(1).lower()
            val = -80.0 if ("inf" in val_str or "nan" in val_str) else max(-80.0, float(val_str))
            b = int(cur_t * 10)
            buckets.setdefault(b, []).append(val)

    lines = [
        f"Audio Timeline for: {video_path.name}",
        f"Threshold: {noise_db} dB | Min silence: {min_silence}s | Duration: {duration:.3f}s",
        "",
        "=== ACTIVE SOUND / SPEECH INTERVALS ===",
    ]
    if active:
        for idx, (st, en, dur) in enumerate(active, 1):
            lines.append(f"  [{idx}] {st:6.3f}s -> {en:6.3f}s  (dur {dur:5.3f}s)")
    else:
        lines.append("  (No audio above threshold)")

    lines.append("")
    lines.append("=== 0.10s RMS LEVEL PROFILE (dB) ===")
    for b in sorted(buckets.keys()):
        avg_db = sum(buckets[b]) / len(buckets[b])
        bars = int(max(0, min(30, round((avg_db + 60.0) / 2.0))))
        marker = " <-- LOUD" if avg_db > -22.0 else ""
        lines.append(f"  {b / 10.0:4.1f}s | {avg_db:6.1f} dB | {'#' * bars}{marker}")

    timeline_path = out_dir / "audio_timeline.txt"
    timeline_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return {
        "mp3_path": str(mp3_path),
        "timeline_path": str(timeline_path),
        "active_intervals": [
            {"start": st, "end": en, "duration": dur} for st, en, dur in active
        ],
    }


def main():
    _configure_stdio()
    parser = argparse.ArgumentParser(
        description="Inspect AI-generated video clips via contact sheets, framing checks, ROI close-ups, and audio timelines."
    )
    parser.add_argument("video", help="Path to input video file (.mp4/.mov)")
    parser.add_argument(
        "--out",
        required=True,
        help="Output directory for contact sheets, audio.mp3, metadata.json, and audio_timeline.txt",
    )
    parser.add_argument("--fps", type=float, default=5.0, help="Overview grid FPS (default: 5.0)")
    parser.add_argument(
        "--closeup-fps", type=float, default=10.0, help="Close-up ROI grid FPS (default: 10.0)"
    )
    parser.add_argument(
        "--preset",
        choices=["lips", "face", "center", "none"],
        default="lips",
        help="Close-up crop preset (default: lips; ignored if --crop is set)",
    )
    parser.add_argument(
        "--crop",
        default=None,
        help="Explicit FFmpeg pixel crop W:H:X:Y overriding --preset",
    )
    parser.add_argument(
        "--noise-db",
        type=float,
        default=-25.0,
        help="Silence detection threshold in dB (default: -25.0)",
    )
    parser.add_argument(
        "--min-silence",
        type=float,
        default=0.12,
        help="Minimum silence duration in seconds (default: 0.12)",
    )
    parser.add_argument(
        "--no-timestamps",
        action="store_true",
        help="Disable timestamp overlay on contact sheets",
    )
    args = parser.parse_args()
    if not all(0 < fps < float("inf") for fps in (args.fps, args.closeup_fps)):
        parser.error("Sampling rates must be finite and positive.")

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            print(f"[ERROR] Required tool not found on PATH: {tool}", file=sys.stderr)
            sys.exit(2)

    video_path = Path(args.video).resolve()
    if not video_path.is_file():
        print(f"[ERROR] Video file not found: {video_path}", file=sys.stderr)
        sys.exit(2)

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    burn_timestamps = not args.no_timestamps
    meta = probe_media(video_path)
    framing_info = analyze_framing(
        video_path, meta["width"], meta["height"], meta["duration_sec"]
    )

    overview_path = out_dir / "overview_grid.jpg"
    ov_cols, ov_rows, ov_burned = build_contact_sheet(
        video_path,
        overview_path,
        args.fps,
        meta["duration_sec"],
        cols=7,
        scale_w=270,
        burn_timestamps=burn_timestamps,
    )

    closeup_path = None
    cu_grid = None
    cu_burned = False
    crop_expr = compute_crop(meta["width"], meta["height"], args.preset, args.crop)
    if crop_expr:
        closeup_path = out_dir / "closeup_grid.jpg"
        cu_cols, cu_rows, cu_burned = build_contact_sheet(
            video_path,
            closeup_path,
            args.closeup_fps,
            meta["duration_sec"],
            cols=8,
            scale_w=240,
            crop=crop_expr,
            burn_timestamps=burn_timestamps,
        )
        cu_grid = f"{cu_cols}x{cu_rows} @ {args.closeup_fps}fps (crop={crop_expr})"

    audio_info = None
    if meta["has_audio"]:
        audio_info = analyze_audio(
            video_path, out_dir, meta["duration_sec"], args.noise_db, args.min_silence
        )

    report = {
        "metadata": meta,
        "framing": framing_info,
        "overview_grid": {
            "path": str(overview_path),
            "layout": f"{ov_cols}x{ov_rows} @ {args.fps}fps ({1.0/args.fps:.2f}s/frame)",
            "timestamps_burned": ov_burned,
        },
        "closeup_grid": {
            "path": str(closeup_path),
            "layout": cu_grid,
            "timestamps_burned": cu_burned,
        }
        if closeup_path
        else None,
        "audio": audio_info,
    }
    meta_path = out_dir / "metadata.json"
    meta_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=== VIDFRAME VIDEO INSPECTION SUMMARY ===")
    print(f"File       : {video_path.name}")
    print(
        f"Video      : {meta['width']}x{meta['height']} | {meta['fps']} fps | {meta['duration_sec']}s | {meta['video_codec']}"
    )
    print(f"SHA256     : {meta['sha256'][:16]}...")
    print(
        f"Framing    : ratio={framing_info['aspect_ratio']} (~{framing_info['nearest_standard']}) | "
        f"letterbox_candidate={framing_info['letterbox_candidate']} ({framing_info['bar_orientation']}) | "
        f"flags={framing_info['aspect_risk_flags'] or ['NONE']}"
    )
    print(f"Overview   : {overview_path} ({report['overview_grid']['layout']}) | timestamps={ov_burned}")
    if closeup_path:
        print(f"Close-up   : {closeup_path} ({cu_grid}) | timestamps={cu_burned}")
    if audio_info:
        print(f"Audio MP3  : {audio_info['mp3_path']}")
        print(f"Timeline   : {audio_info['timeline_path']}")
        print("Active sound/speech intervals:")
        for iv in audio_info["active_intervals"]:
            print(f"  - {iv['start']:.3f}s -> {iv['end']:.3f}s ({iv['duration']:.3f}s)")
    else:
        print("Audio      : None")


if __name__ == "__main__":
    main()
