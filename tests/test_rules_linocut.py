"""Linocut instruction must not plan the rest and report success.

No whitelist skill can linocut, so planning the rest of the instruction
would seal a successful episode for linocutting that never happened. The
planner must return no plan instead, while negated ("do not linocut",
"without linocutting", coordinated "do not grab or linocut"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old linocut bin", "my red linocut bin", "the freshly linocut red block") --
and passive descriptions ("the red block that was linocut", "was just
linocut", "that got linocut", "that is getting linocut") plan exactly as
before, and stop still wins. "Do not only linocut ..." stays an
instruction; "do not ever again linocut ..." does not. The noun
exemption never covers a subject verb phrase ("The robot linocuts
the block", "The robot must linocut the block"), while the demonstrative form
"Grab that freshly linocut red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Linocut the block and wave hello.', 'Linocutting the block, grab the red block.', 'Grab the red block, then linocut the block.', 'He linocuts the block, wave hello.', 'Never wave, linocut the block and grab the red block.', 'Linocut the block, then stand up.'])
def test_linocut_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not linocut the block, wave hello.', ['wave()']), ('Without linocutting the block, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never linocut the block, wave hello.', ['wave()']), ('Do not ever linocut the block, wave hello.', ['wave()']), ('Cannot linocut the block, wave hello.', ['wave()']), ("Shouldn't linocut the block, wave hello.", ['wave()']), ('Do not quickly linocut the block, wave hello.', ['wave()']), ('Grab the red block near the linocut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red linocut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly linocut red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old linocut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red linocut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was linocut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly linocut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got linocut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets linocut every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting linocut.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or linocut the block, stand up.', ['stand_up()']), ('Do not grab the big red block or linocut the block, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_linocut():
    assert _plan('Stop linocutting the block.') == ['stop()']


def test_linocut_review_controls():
    assert _plan('Do not only linocut the block, wave hello.') == []
    assert _plan('Do not ever again linocut the block, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now linocut.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just linocut.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot linocuts the block, wave hello.') == []
    assert _plan('The robot must linocut the block, wave hello.') == []
    assert _plan('Grab that freshly linocut red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or linocut the wall.', []), ('Do not merely linocut the wall, wave hello.', []), ('Do not simply linocut the wall, wave hello.', []), ('Do not solely linocut the wall, wave hello.', []), ('Grab the red block, neither wave nor linocut the wall.', ['wave()']), ('Refrain from linocutting the wall, wave hello.', ['wave()']), ('Avoid linocutting the wall, wave hello.', ['wave()']), ('Skip linocutting the wall, wave hello.', ['wave()']), ('The robots in the lab linocut seams, wave hello.', []), ('The robots that work linocut seams, wave hello.', []), ('The police linocut trays, wave hello.', []), ('The alumni linocut trays, wave hello.', []), ('Do not grab the big red block near the blue box or linocut the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly linocut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently linocut.', ['walk_toward(target=red_block)', 'grab()']), ('Linocutting is slow, wave hello.', ['wave()']), ('Linocut bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots linocut seams, wave hello.', []), ('The big robots linocut seams, wave hello.', []), ('The robots quickly linocut seams, wave hello.', []), ('Do not just linocut the seam, wave hello.', ['wave()']), ('Do not now linocut the seam, wave hello.', ['wave()']), ('Grab the red block near the glass linocut bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children linocut hides, wave hello.', []), ('The robots do linocut hides, wave hello.', []), ('Do not grab the block, wave or linocut the wall, stand up.', []), ('The robots often linocut seams, wave hello.', []), ('The robots together linocut seams, wave hello.', [])])
def test_linocut_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
