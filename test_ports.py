"""Run with METISC and NINA_NARRATIVES set to a checkout with the ontology."""
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NINA = Path(os.environ.get("NINA_NARRATIVES", ROOT.parent / "nina-narratives")) / "ontology"
sys.path.insert(0, str(NINA))
import ports


def test_each_domains_port():
    """Its rows are its port.llp's, and its port fits its card and its rules."""
    folders = sorted(p.parent for p in (ROOT / "domains").glob("*/port.llp"))
    assert [f.name for f in folders] == ["air", "comfort", "scenes"]
    for folder in folders:
        assert (folder / "port.rows").read_text() == ports.compiled(folder), folder.name
        assert ports.check(ports.read(folder), folder) == [], folder.name


def test_a_kind_with_no_is_a_is_refused(tmp_path):
    """CONTROL for the typed ports (plugin-writing 4c): a device type with no class of hers is refused by the compiler,
    never guessed. The air port with its heater's is_a taken out does not compile."""
    folder = tmp_path / "air"
    shutil.copytree(ROOT / "domains" / "air", folder, ignore=shutil.ignore_patterns("build"))
    llp = folder / "port.llp"
    text = llp.read_text()
    assert "is_a(X, heating) :- X : ha_heater.\n" in text
    llp.write_text(text.replace("is_a(X, heating) :- X : ha_heater.\n", ""))
    try:
        ports.compiled(folder)
    except BaseException as e:   # noqa: BLE001 (the compiler's refusal, as ports.compiled raises it)
        assert "ha_heater" in str(e) and "is_a" in str(e), e
    else:
        raise AssertionError("a kind with no is_a compiled")
