import io, json, sys, pathlib
from contextlib import redirect_stdout
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from arabic_shorts.cli import main

def run(argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = main(argv)
    return code, buf.getvalue()

def test_package_json_output():
    code, out = run(["package", "حيل ذكية", "--category", "hacks", "--json"])
    assert code == 0
    data = json.loads(out)
    assert set(data) == {"title", "description", "hashtags", "tags", "pinned_comment"}
    assert "#shorts" in data["title"]
    assert "حيل_مفيدة" in data["hashtags"]
    assert "حيل ذكية" in out  # Arabic kept readable, not \u-escaped

def test_package_default_output_is_markdown():
    code, out = run(["package", "حيل ذكية", "--category", "hacks"])
    assert code == 0
    assert out.startswith("# حيل ذكية #shorts")
    assert "## Tags" in out
