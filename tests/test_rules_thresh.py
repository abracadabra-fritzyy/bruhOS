"""Thresh instruction must not plan the rest and report success.

No whitelist skill can thresh, so planning the rest of the instruction
would seal a successful episode for threshing that never happened. The
planner must return no plan instead, while negated ("do not thresh",
"without threshing", coordinated "do not grab or thresh"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
thresh bin", "my red thresh bin", "the freshly threshed red block") --
and passive descriptions ("the red block that was threshed", "was freshly
threshed") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Thresh the wheat and wave hello.', 'Threshing the wheat, grab the red block.', 'Grab the red block, then thresh the wheat.', 'He threshes the wheat, wave hello.', 'Never wave, thresh the wheat and grab the red block.', 'Thresh the wheat, then stand up.'])
def test_thresh_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not thresh the wheat, wave hello.', ['wave()']), ('Without threshing the wheat, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never thresh the wheat, wave hello.', ['wave()']), ('Do not ever thresh the wheat, wave hello.', ['wave()']), ('Cannot thresh the wheat, wave hello.', ['wave()']), ("Shouldn't thresh the wheat, wave hello.", ['wave()']), ('Do not quickly thresh the wheat, wave hello.', ['wave()']), ('Grab the red block near the thresh bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red thresh bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly threshed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new thresh bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red thresh bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was threshed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly threshed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or thresh the wheat, stand up.', ['stand_up()']), ('Do not grab the big red block or thresh the wheat, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_thresh():
    assert _plan('Stop threshing the wheat.') == ['stop()']

def test_thresh_review_controls():
    assert _plan('Do not only thresh the wall, wave hello.') == []
    assert _plan('Do not ever again thresh the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright thresh bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now threshed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just threshed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got threshed.') == ['walk_toward(target=red_block)', 'grab()']
