import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from arabic_shorts.package import make_package

def test_title_has_shorts():
    assert "#shorts" in make_package("حيل ذكية", "hacks").title

def test_hashtags_relevant_and_capped():
    pkg = make_package("من بكرة هبدأ", "comedy")
    assert len(pkg.hashtags) <= 15
    assert "كوميديا" in pkg.hashtags and "مصر" in pkg.hashtags

def test_empty_topic_rejected():
    try:
        make_package("  ")
        assert False
    except ValueError:
        pass

def test_markdown_sections():
    md = make_package("سورة الضحى", "islamic").to_markdown()
    assert "## Tags" in md and "## Pinned comment" in md
