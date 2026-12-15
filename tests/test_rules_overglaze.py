"""Overglaze instruction must not plan the rest and report success.

No whitelist skill can overglaze, so planning the rest of the instruction
would seal a successful episode for overglazing that never happened. The
planner must return no plan instead, while negated ("do not overglaze",
"without overglazing", coordinated "do not grab or overglaze"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old overglaze bin", "my red overglaze bin", "the freshly overglazed red block") --
and passive descriptions ("the red block that was overglazed", "was just
overglazed", "that got overglazed", "that is getting overglazed") plan exactly as
before, and stop still wins. "Do not only overglaze ..." stays an
instruction; "do not ever again overglaze ..." does not. The noun
exemption never covers a subject verb phrase ("The robot overglazes
the pot", "The robot must overglaze the pot"), while the demonstrative form
"Grab that freshly overglazed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Overglaze the pot and wave hello.', 'Overglazing the pot, grab the red block.', 'Grab the red block, then overglaze the pot.', 'He overglazes the pot, wave hello.', 'Never wave, overglaze the pot and grab the red block.', 'Overglaze the pot, then stand up.'])
def test_overglaze_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not overglaze the pot, wave hello.', ['wave()']), ('Without overglazing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never overglaze the pot, wave hello.', ['wave()']), ('Do not ever overglaze the pot, wave hello.', ['wave()']), ('Cannot overglaze the pot, wave hello.', ['wave()']), ("Shouldn't overglaze the pot, wave hello.", ['wave()']), ('Do not quickly overglaze the pot, wave hello.', ['wave()']), ('Grab the red block near the overglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red overglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly overglazed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old overglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red overglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was overglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly overglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got overglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets overglazed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting overglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or overglaze the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or overglaze the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_overglaze():
    assert _plan('Stop overglazing the pot.') == ['stop()']


def test_overglaze_review_controls():
    assert _plan('Do not only overglaze the pot, wave hello.') == []
    assert _plan('Do not ever again overglaze the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now overglazed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just overglazed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot overglazes the pot, wave hello.') == []
    assert _plan('The robot must overglaze the pot, wave hello.') == []
    assert _plan('Grab that freshly overglazed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or overglaze the wall.', []), ('Do not merely overglaze the wall, wave hello.', []), ('Do not simply overglaze the wall, wave hello.', []), ('Do not solely overglaze the wall, wave hello.', []), ('Grab the red block, neither wave nor overglaze the wall.', ['wave()']), ('Refrain from overglazing the wall, wave hello.', ['wave()']), ('Avoid overglazing the wall, wave hello.', ['wave()']), ('Skip overglazing the wall, wave hello.', ['wave()']), ('The robots in the lab overglaze seams, wave hello.', []), ('The robots that work overglaze seams, wave hello.', []), ('The police overglaze trays, wave hello.', []), ('The alumni overglaze trays, wave hello.', []), ('Do not grab the big red block near the blue box or overglaze the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly overglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently overglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Overglazing is slow, wave hello.', ['wave()']), ('Overglaze bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots overglaze seams, wave hello.', []), ('The big robots overglaze seams, wave hello.', []), ('The robots quickly overglaze seams, wave hello.', []), ('Do not just overglaze the seam, wave hello.', ['wave()']), ('Do not now overglaze the seam, wave hello.', ['wave()']), ('Grab the red block near the glass overglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children overglaze hides, wave hello.', []), ('The robots do overglaze hides, wave hello.', []), ('Do not grab the block, wave or overglaze the wall, stand up.', []), ('The robots often overglaze seams, wave hello.', []), ('The robots together overglaze seams, wave hello.', [])])
def test_overglaze_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
