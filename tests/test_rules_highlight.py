"""Highlight instruction must not plan the rest and report success.

No whitelist skill can highlight, so planning the rest of the instruction
would seal a successful episode for highlighting that never happened. The
planner must return no plan instead, while negated ("do not highlight",
"without highlighting", coordinated "do not grab or highlight"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
highlight bin", "my red highlight bin", "the freshly highlighted red block") --
and passive descriptions ("the red block that was highlighted", "was freshly
highlighted") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Highlight the passage and wave hello.', 'Highlighting the passage, grab the red block.', 'Grab the red block, then highlight the passage.', 'He highlights the passage, wave hello.', 'Never wave, highlight the passage and grab the red block.', 'Highlight the passage, then stand up.'])
def test_highlight_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not highlight the passage, wave hello.', ['wave()']), ('Without highlighting the passage, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never highlight the passage, wave hello.', ['wave()']), ('Do not ever highlight the passage, wave hello.', ['wave()']), ('Cannot highlight the passage, wave hello.', ['wave()']), ("Shouldn't highlight the passage, wave hello.", ['wave()']), ('Do not quickly highlight the passage, wave hello.', ['wave()']), ('Grab the red block near the highlight bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red highlight bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly highlighted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new highlight bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red highlight bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was highlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly highlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or highlight the passage, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_highlight():
    assert _plan('Stop highlighting the passage.') == ['stop()']
