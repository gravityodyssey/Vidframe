#!/usr/bin/env python3
"""
Vidframe Video Diagnostic Inspector (inspect_video.py)
Extracts objective visual contact sheets, close-up ROI grids, audio tracks,
and exact speech/sound timing intervals using ffprobe/ffmpeg.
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


def build_contact_sheet(
    video_path: Path,
    out_img: Path,
    fps: float,
    duration: float,
    cols: int,
    scale_w: int,
    crop: str | None = None,
) -> tuple[int, int]:
    total_frames = max(1, int(math.ceil(duration * fps)) + 1)
    rows = max(1, int(math.ceil(total_frames / cols)))
    filters = [f"fps={fps}"]
    if crop:
        filters.append(f"crop={crop}")
    filters.append(f"scale={scale_w}:-1")
    filters.append(f"tile={cols}x{rows}")
    vf = ",".join(filters)

    cmd = [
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
    proc = run_cmd(cmd)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg contact sheet failed ({out_img.name}): {proc.stderr.strip()}")
    return cols, rows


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
        m_rms = re.search(r"RMS_level=([-0-9.]+|-inf)", line)
        if m_rms:
            val_str = m_rms.group(1)
            val = -80.0 if val_str == "-inf" else max(-80.0, float(val_str))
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
    parser = argparse.ArgumentParser(
        description="Inspect AI-generated video clips via contact sheets, ROI close-ups, and audio timelines."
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
    args = parser.parse_args()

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

    meta = probe_media(video_path)
    overview_path = out_dir / "overview_grid.jpg"
    ov_cols, ov_rows = build_contact_sheet(
        video_path, overview_path, args.fps, meta["duration_sec"], cols=7, scale_w=270
    )

    closeup_path = None
    cu_grid = None
    crop_expr = compute_crop(meta["width"], meta["height"], args.preset, args.crop)
    if crop_expr:
        closeup_path = out_dir / "closeup_grid.jpg"
        cu_cols, cu_rows = build_contact_sheet(
            video_path,
            closeup_path,
            args.closeup_fps,
            meta["duration_sec"],
            cols=8,
            scale_w=240,
            crop=crop_expr,
        )
        cu_grid = f"{cu_cols}x{cu_rows} @ {args.closeup_fps}fps (crop={crop_expr})"

    audio_info = None
    if meta["has_audio"]:
        audio_info = analyze_audio(
            video_path, out_dir, meta["duration_sec"], args.noise_db, args.min_silence
        )

    report = {
        "metadata": meta,
        "overview_grid": {
            "path": str(overview_path),
            "layout": f"{ov_cols}x{ov_rows} @ {args.fps}fps ({1.0/args.fps:.2f}s/frame)",
        },
        "closeup_grid": {
            "path": str(closeup_path),
            "layout": cu_grid,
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
    print(f"Overview   : {overview_path} ({report['overview_grid']['layout']})")
    if closeup_path:
        print(f"Close-up   : {closeup_path} ({cu_grid})")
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
