"""Decatize instruction must not plan the rest and report success.

No whitelist skill can decatize, so planning the rest of the instruction
would seal a successful episode for decatizing that never happened. The
planner must return no plan instead, while negated ("do not decatize",
"without decatizing", coordinated "do not grab or decatize"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old decatize bin", "my red decatize bin", "the freshly decatized red block") --
and passive descriptions ("the red block that was decatized", "was just
decatized", "that got decatized", "that is getting decatized") plan exactly as
before, and stop still wins. "Do not only decatize ..." stays an
instruction; "do not ever again decatize ..." does not. The noun
exemption never covers a subject verb phrase ("The robot decatizes
the cloth", "The robot must decatize the cloth"), while the demonstrative form
"Grab that freshly decatized red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Decatize the cloth and wave hello.', 'Decatizing the cloth, grab the red block.', 'Grab the red block, then decatize the cloth.', 'He decatizes the cloth, wave hello.', 'Never wave, decatize the cloth and grab the red block.', 'Decatize the cloth, then stand up.'])
def test_decatize_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not decatize the cloth, wave hello.', ['wave()']), ('Without decatizing the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never decatize the cloth, wave hello.', ['wave()']), ('Do not ever decatize the cloth, wave hello.', ['wave()']), ('Cannot decatize the cloth, wave hello.', ['wave()']), ("Shouldn't decatize the cloth, wave hello.", ['wave()']), ('Do not quickly decatize the cloth, wave hello.', ['wave()']), ('Grab the red block near the decatize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red decatize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly decatized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old decatize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red decatize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was decatized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly decatized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got decatized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets decatized every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting decatized.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or decatize the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or decatize the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_decatize():
    assert _plan('Stop decatizing the cloth.') == ['stop()']


def test_decatize_review_controls():
    assert _plan('Do not only decatize the cloth, wave hello.') == []
    assert _plan('Do not ever again decatize the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now decatized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just decatized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot decatizes the cloth, wave hello.') == []
    assert _plan('The robot must decatize the cloth, wave hello.') == []
    assert _plan('Grab that freshly decatized red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or decatize the wall.', []), ('Do not merely decatize the wall, wave hello.', []), ('Do not simply decatize the wall, wave hello.', []), ('Do not grab or decatize the wall, wave hello.', ['wave()']), ('Do not grab the big red block or decatize the wall, wave hello.', ['wave()']), ('The robots decatize seams, wave hello.', []), ('The big robots decatize seams, wave hello.', []), ('The robots quickly decatize seams, wave hello.', []), ('Do not just decatize the seam, wave hello.', ['wave()']), ('Do not now decatize the seam, wave hello.', ['wave()']), ('Grab the red block near the glass decatize bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_decatize_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
