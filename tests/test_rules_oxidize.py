"""Oxidize instruction must not plan the rest and report success.

No whitelist skill can oxidize, so planning the rest of the instruction
would seal a successful episode for oxidizing that never happened. The
planner must return no plan instead, while negated ("do not oxidize",
"without oxidizing", coordinated "do not grab or oxidize"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
oxidize bin", "my red oxidize bin", "the freshly oxidized red block") --
and passive descriptions ("the red block that was oxidized", "was just
oxidized", "that got oxidized", "that is getting oxidized") plan exactly as
before, and stop still wins. "Do not only oxidize ..." stays an
instruction; "do not ever again oxidize ..." does not.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Oxidize the metal and wave hello.', 'Oxidizing the metal, grab the red block.', 'Grab the red block, then oxidize the metal.', 'He oxidizes the metal, wave hello.', 'Never wave, oxidize the metal and grab the red block.', 'Oxidize the metal, then stand up.'])
def test_oxidize_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not oxidize the metal, wave hello.', ['wave()']), ('Without oxidizing the metal, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never oxidize the metal, wave hello.', ['wave()']), ('Do not ever oxidize the metal, wave hello.', ['wave()']), ('Cannot oxidize the metal, wave hello.', ['wave()']), ("Shouldn't oxidize the metal, wave hello.", ['wave()']), ('Do not quickly oxidize the metal, wave hello.', ['wave()']), ('Grab the red block near the oxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red oxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly oxidized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new oxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red oxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was oxidized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly oxidized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got oxidized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets oxidized every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting oxidized.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or oxidize the metal, stand up.', ['stand_up()']), ('Do not grab the big red block or oxidize the metal, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_oxidize():
    assert _plan('Stop oxidizing the metal.') == ['stop()']


def test_oxidize_review_controls():
    assert _plan('Do not only oxidize the metal, wave hello.') == []
    assert _plan('Do not ever again oxidize the metal, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright oxidize bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now oxidized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just oxidized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got oxidized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Never again oxidize the metal, wave hello.') == ['wave()']


@pytest.mark.parametrize("text,expected", [('The robot oxidizes the panel, wave hello.', []), ('The robot must oxidize the panel, wave hello.', []), ('My robot oxidizes the panel, wave hello.', []), ('Grab that freshly oxidised red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again oxidize the panel, wave hello.', ['wave()']), ('Do not only oxidize the panel, wave hello.', []), ('Grab the red block near the big shiny new red oxidize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just oxidised.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now oxidised.', ['walk_toward(target=red_block)', 'grab()'])])
def test_oxidize_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('The robots oxidize seams, wave hello.', []), ('The big robots oxidize seams, wave hello.', []), ('The robots quickly oxidize seams, wave hello.', []), ('Do not just oxidize the seam, wave hello.', ['wave()']), ('Do not now oxidize the seam, wave hello.', ['wave()']), ('Grab the red block near the glass oxidize bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_oxidize_plural_subject_and_just_negation_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or oxidize the wall.', []), ('Do not merely oxidize the wall, wave hello.', []), ('Do not simply oxidize the wall, wave hello.', []), ('Do not grab or oxidize the wall, wave hello.', ['wave()']), ('Do not grab the big red block or oxidize the wall, wave hello.', ['wave()']), ('The robots oxidize seams, wave hello.', []), ('The big robots oxidize seams, wave hello.', []), ('The robots quickly oxidize seams, wave hello.', []), ('Do not just oxidize the seam, wave hello.', ['wave()']), ('Do not now oxidize the seam, wave hello.', ['wave()']), ('Grab the red block near the glass oxidize bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_oxidize_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
