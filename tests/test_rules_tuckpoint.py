"""Tuckpoint instruction must not plan the rest and report success.

No whitelist skill can tuckpoint, so planning the rest of the instruction
would seal a successful episode for tuckpointing that never happened. The
planner must return no plan instead, while negated ("do not tuckpoint",
"without tuckpointing", coordinated "do not grab or tuckpoint"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tuckpoint bin", "my red tuckpoint bin", "the freshly tuckpointed red block") --
and passive descriptions ("the red block that was tuckpointed", "was just
tuckpointed", "that got tuckpointed", "that is getting tuckpointed") plan exactly as
before, and stop still wins. "Do not only tuckpoint ..." stays an
instruction; "do not ever again tuckpoint ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tuckpoints
the wall", "The robot must tuckpoint the wall"), while the demonstrative form
"Grab that freshly tuckpointed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tuckpoint the wall and wave hello.', 'Tuckpointing the wall, grab the red block.', 'Grab the red block, then tuckpoint the wall.', 'He tuckpoints the wall, wave hello.', 'Never wave, tuckpoint the wall and grab the red block.', 'Tuckpoint the wall, then stand up.'])
def test_tuckpoint_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tuckpoint the wall, wave hello.', ['wave()']), ('Without tuckpointing the wall, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tuckpoint the wall, wave hello.', ['wave()']), ('Do not ever tuckpoint the wall, wave hello.', ['wave()']), ('Cannot tuckpoint the wall, wave hello.', ['wave()']), ("Shouldn't tuckpoint the wall, wave hello.", ['wave()']), ('Do not quickly tuckpoint the wall, wave hello.', ['wave()']), ('Grab the red block near the tuckpoint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tuckpoint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly tuckpointed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tuckpoint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tuckpoint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was tuckpointed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly tuckpointed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got tuckpointed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets tuckpointed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting tuckpointed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tuckpoint the wall, stand up.', ['stand_up()']), ('Do not grab the big red block or tuckpoint the wall, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tuckpoint():
    assert _plan('Stop tuckpointing the wall.') == ['stop()']


def test_tuckpoint_review_controls():
    assert _plan('Do not only tuckpoint the wall, wave hello.') == []
    assert _plan('Do not ever again tuckpoint the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now tuckpointed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just tuckpointed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tuckpoints the wall, wave hello.') == []
    assert _plan('The robot must tuckpoint the wall, wave hello.') == []
    assert _plan('Grab that freshly tuckpointed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tuckpoint the wall.', []), ('Do not merely tuckpoint the wall, wave hello.', []), ('Do not simply tuckpoint the wall, wave hello.', []), ('Do not solely tuckpoint the wall, wave hello.', []), ('Grab the red block, neither wave nor tuckpoint the wall.', ['wave()']), ('Refrain from tuckpointing the wall, wave hello.', ['wave()']), ('Avoid tuckpointing the wall, wave hello.', ['wave()']), ('Skip tuckpointing the wall, wave hello.', ['wave()']), ('The robots in the lab tuckpoint seams, wave hello.', []), ('The robots that work tuckpoint seams, wave hello.', []), ('The police tuckpoint trays, wave hello.', []), ('The alumni tuckpoint trays, wave hello.', []), ('Do not grab the big red block near the blue box or tuckpoint the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly tuckpointed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently tuckpointed.', ['walk_toward(target=red_block)', 'grab()']), ('Tuckpointing is slow, wave hello.', ['wave()']), ('Tuckpoint bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tuckpoint seams, wave hello.', []), ('The big robots tuckpoint seams, wave hello.', []), ('The robots quickly tuckpoint seams, wave hello.', []), ('Do not just tuckpoint the seam, wave hello.', ['wave()']), ('Do not now tuckpoint the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tuckpoint bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tuckpoint hides, wave hello.', []), ('The robots do tuckpoint hides, wave hello.', []), ('Do not grab the block, wave or tuckpoint the wall, stand up.', []), ('The robots often tuckpoint seams, wave hello.', []), ('The robots together tuckpoint seams, wave hello.', [])])
def test_tuckpoint_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
