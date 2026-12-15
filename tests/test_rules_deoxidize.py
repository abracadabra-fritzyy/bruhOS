"""Deoxidize instruction must not plan the rest and report success.

No whitelist skill can deoxidize, so planning the rest of the instruction
would seal a successful episode for deoxidizing that never happened. The
planner must return no plan instead, while negated ("do not deoxidize",
"without deoxidizing", coordinated "do not grab or deoxidize"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
deoxidize bin", "my red deoxidize bin", "the freshly deoxidized red block") --
and passive descriptions ("the red block that was deoxidized", "was just
deoxidized", "that got deoxidized", "that is getting deoxidized") plan exactly as
before, and stop still wins. "Do not only deoxidize ..." stays an
instruction; "do not ever again deoxidize ..." does not.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Deoxidize the metal and wave hello.', 'Deoxidizing the metal, grab the red block.', 'Grab the red block, then deoxidize the metal.', 'He deoxidizes the metal, wave hello.', 'Never wave, deoxidize the metal and grab the red block.', 'Deoxidize the metal, then stand up.'])
def test_deoxidize_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not deoxidize the metal, wave hello.', ['wave()']), ('Without deoxidizing the metal, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never deoxidize the metal, wave hello.', ['wave()']), ('Do not ever deoxidize the metal, wave hello.', ['wave()']), ('Cannot deoxidize the metal, wave hello.', ['wave()']), ("Shouldn't deoxidize the metal, wave hello.", ['wave()']), ('Do not quickly deoxidize the metal, wave hello.', ['wave()']), ('Grab the red block near the deoxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red deoxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly deoxidized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new deoxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red deoxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was deoxidized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly deoxidized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got deoxidized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets deoxidized every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting deoxidized.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or deoxidize the metal, stand up.', ['stand_up()']), ('Do not grab the big red block or deoxidize the metal, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_deoxidize():
    assert _plan('Stop deoxidizing the metal.') == ['stop()']


def test_deoxidize_review_controls():
    assert _plan('Do not only deoxidize the metal, wave hello.') == []
    assert _plan('Do not ever again deoxidize the metal, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright deoxidize bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now deoxidized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just deoxidized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got deoxidized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Never again deoxidize the metal, wave hello.') == ['wave()']


@pytest.mark.parametrize("text,expected", [('The robot deoxidizes the panel, wave hello.', []), ('The robot must deoxidize the panel, wave hello.', []), ('My robot deoxidizes the panel, wave hello.', []), ('Grab that freshly deoxidised red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again deoxidize the panel, wave hello.', ['wave()']), ('Do not only deoxidize the panel, wave hello.', []), ('Grab the red block near the big shiny new red deoxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just deoxidised.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now deoxidised.', ['walk_toward(target=red_block)', 'grab()'])])
def test_deoxidize_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('The robots deoxidize seams, wave hello.', []), ('The big robots deoxidize seams, wave hello.', []), ('The robots quickly deoxidize seams, wave hello.', []), ('Do not just deoxidize the seam, wave hello.', ['wave()']), ('Do not now deoxidize the seam, wave hello.', ['wave()']), ('Grab the red block near the glass deoxidize bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_deoxidize_plural_subject_and_just_negation_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or deoxidize the wall.', []), ('Do not merely deoxidize the wall, wave hello.', []), ('Do not simply deoxidize the wall, wave hello.', []), ('Do not grab or deoxidize the wall, wave hello.', ['wave()']), ('Do not grab the big red block or deoxidize the wall, wave hello.', ['wave()']), ('The robots deoxidize seams, wave hello.', []), ('The big robots deoxidize seams, wave hello.', []), ('The robots quickly deoxidize seams, wave hello.', []), ('Do not just deoxidize the seam, wave hello.', ['wave()']), ('Do not now deoxidize the seam, wave hello.', ['wave()']), ('Grab the red block near the glass deoxidize bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_deoxidize_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
