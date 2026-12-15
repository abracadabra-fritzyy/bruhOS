"""Lehr instruction must not plan the rest and report success.

No whitelist skill can lehr, so planning the rest of the instruction
would seal a successful episode for lehring that never happened. The
planner must return no plan instead, while negated ("do not lehr",
"without lehring", coordinated "do not grab or lehr"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old lehr bin", "my red lehr bin", "the freshly lehred red block") --
and passive descriptions ("the red block that was lehred", "was just
lehred", "that got lehred", "that is getting lehred") plan exactly as
before, and stop still wins. "Do not only lehr ..." stays an
instruction; "do not ever again lehr ..." does not. The noun
exemption never covers a subject verb phrase ("The robot lehrs
the glass", "The robot must lehr the glass"), while the demonstrative form
"Grab that freshly lehred red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Lehr the glass and wave hello.', 'Lehring the glass, grab the red block.', 'Grab the red block, then lehr the glass.', 'He lehrs the glass, wave hello.', 'Never wave, lehr the glass and grab the red block.', 'Lehr the glass, then stand up.'])
def test_lehr_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not lehr the glass, wave hello.', ['wave()']), ('Without lehring the glass, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never lehr the glass, wave hello.', ['wave()']), ('Do not ever lehr the glass, wave hello.', ['wave()']), ('Cannot lehr the glass, wave hello.', ['wave()']), ("Shouldn't lehr the glass, wave hello.", ['wave()']), ('Do not quickly lehr the glass, wave hello.', ['wave()']), ('Grab the red block near the lehr bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red lehr bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly lehred red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old lehr bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red lehr bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was lehred.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly lehred.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got lehred.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets lehred every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting lehred.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or lehr the glass, stand up.', ['stand_up()']), ('Do not grab the big red block or lehr the glass, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_lehr():
    assert _plan('Stop lehring the glass.') == ['stop()']


def test_lehr_review_controls():
    assert _plan('Do not only lehr the glass, wave hello.') == []
    assert _plan('Do not ever again lehr the glass, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now lehred.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just lehred.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot lehrs the glass, wave hello.') == []
    assert _plan('The robot must lehr the glass, wave hello.') == []
    assert _plan('Grab that freshly lehred red block.') == ['walk_toward(target=red_block)', 'grab()']
