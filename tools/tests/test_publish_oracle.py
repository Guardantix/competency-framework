import subprocess

import markdown_it
import pytest

from competency_tools.config import load_role
from competency_tools.models import ROLES
from competency_tools.publish import _MD_VERSION, check_published_anchors, publish_role, split_banner
from competency_tools.publish_md import build_published_md, check_md_anchors
from tests.conftest import FIXTURES, REPO

_PREFIXES = FIXTURES / "published_prefixes"


def _role_yaml(role: str):
    return REPO / f"{role}-framework" / "role.yaml"


def test_renderer_version_pinned():
    # A mismatched environment fails here with a clear cause BEFORE any byte-diff (spec §5/§6).
    assert markdown_it.__version__ == _MD_VERSION


@pytest.mark.parametrize("role", ROLES)
def test_discarded_banner_prefix_matches_committed_pin(role):
    # Compared BEFORE the HTML byte-check: a chrome-shaped prose change above the first "## N)"
    # fails even when published/*.html is byte-unchanged (no silent content loss; spec §3.4/§6).
    rc = load_role(_role_yaml(role))
    for i, part in enumerate(rc.parts, start=1):
        md = rc.output_path(part.file).read_text(encoding="utf-8")
        prefix, _ = split_banner(md, part_label=f"part {i}")
        pin = (_PREFIXES / f"{role}-part{i}.txt").read_text(encoding="utf-8")
        assert prefix == pin, f"{role} part {i}: pre-section content changed — confirm chrome vs content"


@pytest.mark.parametrize("role", ROLES)
def test_published_html_is_byte_pinned(role):
    publish_role(_role_yaml(role))
    rel = f"{role}-framework/published/{role}-framework.html"
    # `git diff` is blind to never-added files, so first assert the artifact is actually tracked
    # (an onboarded role whose published/*.html was never committed would otherwise pass unseen),
    # then assert it has not drifted from the committed bytes.
    tracked = subprocess.run(["git", "ls-files", "--error-unmatch", "--", rel],
                             cwd=REPO, capture_output=True, text=True)
    assert tracked.returncode == 0, f"{role} published HTML is untracked — commit it: {rel}"
    r = subprocess.run(["git", "diff", "--exit-code", "--", rel],
                       cwd=REPO, capture_output=True, text=True)
    assert r.returncode == 0, f"{role} published HTML drifted from committed:\n{r.stdout}"


@pytest.mark.parametrize("role", ROLES)
def test_published_anchors_resolve(role):
    html = (REPO / f"{role}-framework" / "published" / f"{role}-framework.html").read_text(encoding="utf-8")
    assert check_published_anchors(html) == []


@pytest.mark.parametrize("role", ROLES)
def test_published_md_is_byte_pinned(role):
    publish_role(_role_yaml(role))   # writes both .html and .md
    rel = f"{role}-framework/published/{role}-framework.md"
    tracked = subprocess.run(["git", "ls-files", "--error-unmatch", "--", rel],
                             cwd=REPO, capture_output=True, text=True)
    assert tracked.returncode == 0, f"{role} published Markdown is untracked — commit it: {rel}"
    r = subprocess.run(["git", "diff", "--exit-code", "--", rel],
                       cwd=REPO, capture_output=True, text=True)
    assert r.returncode == 0, f"{role} published Markdown drifted from committed:\n{r.stdout}"


@pytest.mark.parametrize("role", ROLES)
def test_published_md_anchors_resolve(role):
    md = (REPO / f"{role}-framework" / "published" / f"{role}-framework.md").read_text(encoding="utf-8")
    assert check_md_anchors(md) == []


@pytest.mark.parametrize("role", ROLES)
def test_published_md_is_deterministic(role):
    _, a = build_published_md(_role_yaml(role))
    _, b = build_published_md(_role_yaml(role))
    assert a == b
