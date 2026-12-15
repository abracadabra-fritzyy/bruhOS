"""Disgorge instruction must not plan the rest and report success.

No whitelist skill can disgorge, so planning the rest of the instruction
would seal a successful episode for disgorging that never happened. The
planner must return no plan instead, while negated ("do not disgorge",
"without disgorging", coordinated "do not grab or disgorge"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old disgorge bin", "my red disgorge bin", "the freshly disgorged red block") --
and passive descriptions ("the red block that was disgorged", "was just
disgorged", "that got disgorged", "that is getting disgorged") plan exactly as
before, and stop still wins. "Do not only disgorge ..." stays an
instruction; "do not ever again disgorge ..." does not. The noun
exemption never covers a subject verb phrase ("The robot disgorges
the bottle", "The robot must disgorge the bottle"), while the demonstrative form
"Grab that freshly disgorged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Disgorge the bottle and wave hello.', 'Disgorging the bottle, grab the red block.', 'Grab the red block, then disgorge the bottle.', 'He disgorges the bottle, wave hello.', 'Never wave, disgorge the bottle and grab the red block.', 'Disgorge the bottle, then stand up.'])
def test_disgorge_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not disgorge the bottle, wave hello.', ['wave()']), ('Without disgorging the bottle, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never disgorge the bottle, wave hello.', ['wave()']), ('Do not ever disgorge the bottle, wave hello.', ['wave()']), ('Cannot disgorge the bottle, wave hello.', ['wave()']), ("Shouldn't disgorge the bottle, wave hello.", ['wave()']), ('Do not quickly disgorge the bottle, wave hello.', ['wave()']), ('Grab the red block near the disgorge bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red disgorge bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly disgorged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old disgorge bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red disgorge bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was disgorged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly disgorged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got disgorged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets disgorged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting disgorged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or disgorge the bottle, stand up.', ['stand_up()']), ('Do not grab the big red block or disgorge the bottle, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_disgorge():
    assert _plan('Stop disgorging the bottle.') == ['stop()']


def test_disgorge_review_controls():
    assert _plan('Do not only disgorge the bottle, wave hello.') == []
    assert _plan('Do not ever again disgorge the bottle, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now disgorged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just disgorged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot disgorges the bottle, wave hello.') == []
    assert _plan('The robot must disgorge the bottle, wave hello.') == []
    assert _plan('Grab that freshly disgorged red block.') == ['walk_toward(target=red_block)', 'grab()']
