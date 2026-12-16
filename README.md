# Arabic Shorts Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)


Open-source Python CLI for Arabic YouTube Shorts creators: generate a
publishing package (title, description, relevant hashtags for Egypt / Arab /
world audiences, tags, pinned comment) and check a video file against Shorts
specs (vertical 1080×1920, duration, codecs) with `ffprobe`.

## أدوات الشورتس العربية

أداة مفتوحة المصدر لصنّاع الشورتس بالعربية: توليد حزمة نشر جاهزة
(عنوان ووصف وهاشتاجات مرتبطة بمصر والدول العربية والعالم وعلامات وتعليق
مثبّت) وفحص مواصفات الفيديو قبل الرفع.

## Install / التثبيت

```bash
git clone https://github.com/MoJoo012/arabic-shorts-toolkit.git
cd arabic-shorts-toolkit
# optional, for the `check` command: install ffmpeg (provides ffprobe)
```

No third-party Python dependencies. Python 3.10+.

## Usage / الاستخدام

```bash
python -m arabic_shorts.cli package "٤ حيل بسيطة ستدهشك" --category hacks \
  --hook "الأخيرة هي الأقوى!" --question "أي حيلة ستجرّبها أولًا؟"

# machine-readable output, e.g. to pipe into other tools
python -m arabic_shorts.cli package "٤ حيل بسيطة ستدهشك" --category hacks --json

python -m arabic_shorts.cli check my-short.mp4
```

`--json` prints the package as a JSON object with `title`, `description`,
`hashtags`, `tags` and `pinned_comment`. Hashtags are listed without the leading
`#` that the Markdown output adds. Without `--json` the output is Markdown.

Categories: `hacks`, `comedy`, `kids`, `football`, `islamic`, `general`.

## Principles

- Hashtags stay **relevant** to the content (max 15) — no unrelated stuffing.
- No copyrighted material: this tool only generates text metadata and checks
  your own files.
- No view guarantees: good metadata helps discovery; retention decides.

## Tests

```bash
python -m pytest tests/   # or: python -m unittest discover -s tests
```

## License

MIT — see [LICENSE](LICENSE). Contributions welcome via issues and PRs.

## Example output

See [examples/example-package.md](examples/example-package.md) for a full generated package.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) — good first issues are labeled `good first issue`.
