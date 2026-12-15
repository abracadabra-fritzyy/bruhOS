"""Punchneedle instruction must not plan the rest and report success.

No whitelist skill can punchneedle, so planning the rest of the instruction
would seal a successful episode for punchneedling that never happened. The
planner must return no plan instead, while negated ("do not punchneedle",
"without punchneedling", coordinated "do not grab or punchneedle"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old punchneedle bin", "my red punchneedle bin", "the freshly punchneedled red block") --
and passive descriptions ("the red block that was punchneedled", "was just
punchneedled", "that got punchneedled", "that is getting punchneedled") plan exactly as
before, and stop still wins. "Do not only punchneedle ..." stays an
instruction; "do not ever again punchneedle ..." does not. The noun
exemption never covers a subject verb phrase ("The robot punchneedles
the cloth", "The robot must punchneedle the cloth"), while the demonstrative form
"Grab that freshly punchneedled red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Punchneedle the cloth and wave hello.', 'Punchneedling the cloth, grab the red block.', 'Grab the red block, then punchneedle the cloth.', 'He punchneedles the cloth, wave hello.', 'Never wave, punchneedle the cloth and grab the red block.', 'Punchneedle the cloth, then stand up.'])
def test_punchneedle_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not punchneedle the cloth, wave hello.', ['wave()']), ('Without punchneedling the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never punchneedle the cloth, wave hello.', ['wave()']), ('Do not ever punchneedle the cloth, wave hello.', ['wave()']), ('Cannot punchneedle the cloth, wave hello.', ['wave()']), ("Shouldn't punchneedle the cloth, wave hello.", ['wave()']), ('Do not quickly punchneedle the cloth, wave hello.', ['wave()']), ('Grab the red block near the punchneedle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red punchneedle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly punchneedled red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old punchneedle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red punchneedle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was punchneedled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly punchneedled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got punchneedled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets punchneedled every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting punchneedled.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or punchneedle the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or punchneedle the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_punchneedle():
    assert _plan('Stop punchneedling the cloth.') == ['stop()']


def test_punchneedle_review_controls():
    assert _plan('Do not only punchneedle the cloth, wave hello.') == []
    assert _plan('Do not ever again punchneedle the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now punchneedled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just punchneedled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot punchneedles the cloth, wave hello.') == []
    assert _plan('The robot must punchneedle the cloth, wave hello.') == []
    assert _plan('Grab that freshly punchneedled red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or punchneedle the wall.', []), ('Do not merely punchneedle the wall, wave hello.', []), ('Do not simply punchneedle the wall, wave hello.', []), ('Do not solely punchneedle the wall, wave hello.', []), ('Grab the red block, neither wave nor punchneedle the wall.', ['wave()']), ('Refrain from punchneedling the wall, wave hello.', ['wave()']), ('Avoid punchneedling the wall, wave hello.', ['wave()']), ('Skip punchneedling the wall, wave hello.', ['wave()']), ('The robots in the lab punchneedle seams, wave hello.', []), ('The robots that work punchneedle seams, wave hello.', []), ('The police punchneedle trays, wave hello.', []), ('The alumni punchneedle trays, wave hello.', []), ('Do not grab the big red block near the blue box or punchneedle the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly punchneedled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently punchneedled.', ['walk_toward(target=red_block)', 'grab()']), ('Punchneedling is slow, wave hello.', ['wave()']), ('Punchneedle bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots punchneedle seams, wave hello.', []), ('The big robots punchneedle seams, wave hello.', []), ('The robots quickly punchneedle seams, wave hello.', []), ('Do not just punchneedle the seam, wave hello.', ['wave()']), ('Do not now punchneedle the seam, wave hello.', ['wave()']), ('Grab the red block near the glass punchneedle bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children punchneedle hides, wave hello.', []), ('The robots do punchneedle hides, wave hello.', []), ('Do not grab the block, wave or punchneedle the wall, stand up.', []), ('The robots often punchneedle seams, wave hello.', []), ('The robots together punchneedle seams, wave hello.', [])])
def test_punchneedle_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
