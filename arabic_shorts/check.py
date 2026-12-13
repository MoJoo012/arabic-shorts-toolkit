"""Check a video file against YouTube Shorts specs using ffprobe."""
from __future__ import annotations
import json, shutil, subprocess
from dataclasses import dataclass

@dataclass
class Report:
    path: str
    width: int = 0
    height: int = 0
    duration: float = 0.0
    video_codec: str = ""
    audio_codec: str = ""
    problems: list[str] | None = None

    @property
    def ok(self) -> bool:
        return not self.problems

def check_video(path: str, max_seconds: float = 180.0) -> Report:
    if not shutil.which("ffprobe"):
        raise RuntimeError("ffprobe not found; install ffmpeg")
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_streams", "-show_format", path],
        capture_output=True, text=True, check=True)
    data = json.loads(out.stdout)
    rep = Report(path=path, problems=[])
    for s in data.get("streams", []):
        if s.get("codec_type") == "video" and not rep.video_codec:
            rep.width, rep.height = int(s.get("width", 0)), int(s.get("height", 0))
            rep.video_codec = s.get("codec_name", "")
        if s.get("codec_type") == "audio" and not rep.audio_codec:
            rep.audio_codec = s.get("codec_name", "")
    rep.duration = float(data.get("format", {}).get("duration", 0) or 0)
    if not rep.video_codec:
        rep.problems.append("no video stream")
    if rep.height <= rep.width:
        rep.problems.append(f"not vertical: {rep.width}x{rep.height}")
    if (rep.width, rep.height) != (1080, 1920):
        rep.problems.append(f"not 1080x1920: {rep.width}x{rep.height} (warning-level)")
    if rep.duration <= 0 or rep.duration > max_seconds:
        rep.problems.append(f"duration {rep.duration:.1f}s outside 0-{max_seconds:.0f}s")
    if not rep.audio_codec:
        rep.problems.append("no audio stream")
    return rep
