"""Pure-logic checks for the scripts/fx effects toolkit (adapted from taga-edit)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "fx"))

import join_clips  # noqa: E402
import synth_sfx  # noqa: E402
import zoom  # noqa: E402


def test_clips_join_in_natural_order():
    names = ["CLIP 10.mp4", "CLIP 2.mp4", "CLIP 1.mp4"]
    assert sorted(names, key=join_clips.natural_key) == ["CLIP 1.mp4", "CLIP 2.mp4", "CLIP 10.mp4"]


def test_mix_alternates_transitions_and_none_is_a_hard_cut():
    assert join_clips.side_kinds(4, "mix") == ["zoom", "flash", "zoom"]
    assert join_clips.side_kinds(3, "none") == []


def test_gentle_zoom_passes():
    zoom.validate([(0, 1.0, None), (2.0, 1.06, None), (4.0, 1.06, None), (6.0, 1.0, None)])


def test_fast_zoom_in_is_rejected():
    with pytest.raises(SystemExit, match="too fast"):
        zoom.validate([(0, 1.0, None), (0.5, 1.1, None)])


def test_punch_in_is_allowed_but_capped():
    zoom.validate([(0, 1.0, None), (0.3, 1.2, "out"), (3.5, 1.0, None)])
    with pytest.raises(SystemExit, match="too close"):
        zoom.validate([(0, 1.0, None), (0.3, 1.4, "out"), (8.0, 1.0, None)])


def test_slam_gets_a_swish_before_and_a_thud_on_the_hit():
    names = [name for _, name, _ in synth_sfx.kinetic_events(
        [{"text": "NO", "start": 1.0, "end": 2.0, "style": "slam"}])]
    assert names[:2] == ["swish", "thud"]
