"""Singe instruction must not plan the rest and report success.

No whitelist skill can singe, so planning the rest of the instruction
would seal a successful episode for singeing that never happened. The
planner must return no plan instead, while negated ("do not singe",
"without singeing", coordinated "do not grab or singe"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old singe bin", "my red singe bin", "the freshly singed red block") --
and passive descriptions ("the red block that was singed", "was just
singed", "that got singed", "that is getting singed") plan exactly as
before, and stop still wins. "Do not only singe ..." stays an
instruction; "do not ever again singe ..." does not. The noun
exemption never covers a subject verb phrase ("The robot singes
the cloth", "The robot must singe the cloth"), while the demonstrative form
"Grab that freshly singed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Singe the cloth and wave hello.', 'Singeing the cloth, grab the red block.', 'Grab the red block, then singe the cloth.', 'He singes the cloth, wave hello.', 'Never wave, singe the cloth and grab the red block.', 'Singe the cloth, then stand up.'])
def test_singe_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not singe the cloth, wave hello.', ['wave()']), ('Without singeing the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never singe the cloth, wave hello.', ['wave()']), ('Do not ever singe the cloth, wave hello.', ['wave()']), ('Cannot singe the cloth, wave hello.', ['wave()']), ("Shouldn't singe the cloth, wave hello.", ['wave()']), ('Do not quickly singe the cloth, wave hello.', ['wave()']), ('Grab the red block near the singe bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red singe bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly singed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old singe bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red singe bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was singed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly singed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got singed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets singed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting singed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or singe the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or singe the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_singe():
    assert _plan('Stop singeing the cloth.') == ['stop()']


def test_singe_review_controls():
    assert _plan('Do not only singe the cloth, wave hello.') == []
    assert _plan('Do not ever again singe the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now singed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just singed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot singes the cloth, wave hello.') == []
    assert _plan('The robot must singe the cloth, wave hello.') == []
    assert _plan('Grab that freshly singed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or singe the wall.', []), ('Do not merely singe the wall, wave hello.', []), ('Do not simply singe the wall, wave hello.', []), ('Do not grab or singe the wall, wave hello.', ['wave()']), ('Do not grab the big red block or singe the wall, wave hello.', ['wave()']), ('The robots singe seams, wave hello.', []), ('The big robots singe seams, wave hello.', []), ('The robots quickly singe seams, wave hello.', []), ('Do not just singe the seam, wave hello.', ['wave()']), ('Do not now singe the seam, wave hello.', ['wave()']), ('Grab the red block near the glass singe bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_singe_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
