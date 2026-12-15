"""Nitridize instruction must not plan the rest and report success.

No whitelist skill can nitridize, so planning the rest of the instruction
would seal a successful episode for nitridizing that never happened. The
planner must return no plan instead, while negated ("do not nitridize",
"without nitridizing", coordinated "do not grab or nitridize"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old nitridize bin", "my red nitridize bin", "the freshly nitridized red block") --
and passive descriptions ("the red block that was nitridized", "was just
nitridized", "that got nitridized", "that is getting nitridized") plan exactly as
before, and stop still wins. "Do not only nitridize ..." stays an
instruction; "do not ever again nitridize ..." does not. The noun
exemption never covers a subject verb phrase ("The robot nitridizes
the steel", "The robot must nitridize the steel"), while the demonstrative form
"Grab that freshly nitridized red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Nitridize the steel and wave hello.', 'Nitridizing the steel, grab the red block.', 'Grab the red block, then nitridize the steel.', 'He nitridizes the steel, wave hello.', 'Never wave, nitridize the steel and grab the red block.', 'Nitridize the steel, then stand up.'])
def test_nitridize_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not nitridize the steel, wave hello.', ['wave()']), ('Without nitridizing the steel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never nitridize the steel, wave hello.', ['wave()']), ('Do not ever nitridize the steel, wave hello.', ['wave()']), ('Cannot nitridize the steel, wave hello.', ['wave()']), ("Shouldn't nitridize the steel, wave hello.", ['wave()']), ('Do not quickly nitridize the steel, wave hello.', ['wave()']), ('Grab the red block near the nitridize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red nitridize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly nitridized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old nitridize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red nitridize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was nitridized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly nitridized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got nitridized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets nitridized every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting nitridized.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or nitridize the steel, stand up.', ['stand_up()']), ('Do not grab the big red block or nitridize the steel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_nitridize():
    assert _plan('Stop nitridizing the steel.') == ['stop()']


def test_nitridize_review_controls():
    assert _plan('Do not only nitridize the steel, wave hello.') == []
    assert _plan('Do not ever again nitridize the steel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now nitridized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just nitridized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot nitridizes the steel, wave hello.') == []
    assert _plan('The robot must nitridize the steel, wave hello.') == []
    assert _plan('Grab that freshly nitridized red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('The robots nitridize seams, wave hello.', []), ('The big robots nitridize seams, wave hello.', []), ('The robots quickly nitridize seams, wave hello.', []), ('Do not just nitridize the seam, wave hello.', ['wave()']), ('Do not now nitridize the seam, wave hello.', ['wave()']), ('Grab the red block near the glass nitridize bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_nitridize_plural_subject_and_just_negation_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or nitridize the wall.', []), ('Do not merely nitridize the wall, wave hello.', []), ('Do not simply nitridize the wall, wave hello.', []), ('Do not grab or nitridize the wall, wave hello.', ['wave()']), ('Do not grab the big red block or nitridize the wall, wave hello.', ['wave()']), ('The robots nitridize seams, wave hello.', []), ('The big robots nitridize seams, wave hello.', []), ('The robots quickly nitridize seams, wave hello.', []), ('Do not just nitridize the seam, wave hello.', ['wave()']), ('Do not now nitridize the seam, wave hello.', ['wave()']), ('Grab the red block near the glass nitridize bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_nitridize_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
