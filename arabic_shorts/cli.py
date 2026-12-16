"""CLI: arabic-shorts package|check"""
from __future__ import annotations
import argparse, json, sys
from dataclasses import asdict
from .package import make_package, CATEGORIES
from .check import check_video

def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="arabic-shorts")
    sub = p.add_subparsers(dest="cmd", required=True)
    pk = sub.add_parser("package", help="generate a publishing package")
    pk.add_argument("topic")
    pk.add_argument("--category", choices=sorted(CATEGORIES), default="general")
    pk.add_argument("--hook", default="")
    pk.add_argument("--question", default="")
    pk.add_argument("--json", action="store_true", help="print the package as JSON")
    ck = sub.add_parser("check", help="check video specs with ffprobe")
    ck.add_argument("file")
    a = p.parse_args(argv)
    if a.cmd == "package":
        pkg = make_package(a.topic, a.category, hook=a.hook, question=a.question)
        if a.json:
            print(json.dumps(asdict(pkg), ensure_ascii=False, indent=2))
        else:
            print(pkg.to_markdown())
        return 0
    rep = check_video(a.file)
    print(f"{rep.path}: {rep.width}x{rep.height} {rep.duration:.1f}s "
          f"video={rep.video_codec} audio={rep.audio_codec}")
    for prob in rep.problems or []:
        print(" -", prob)
    return 0 if rep.ok else 1

if __name__ == "__main__":
    sys.exit(main())
