"""Dock instruction must not plan the rest and report success.

No whitelist skill can dock, so planning the rest of the instruction
would seal a successful episode for docking that never happened. The
planner must return no plan instead, while negated ("do not dock",
"without docking", coordinated "do not grab or dock"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old dock bin", "my red dock bin", "the freshly docked red block") --
and passive descriptions ("the red block that was docked", "was just
docked", "that got docked", "that is getting docked") plan exactly as
before, and stop still wins. "Do not only dock ..." stays an
instruction; "do not ever again dock ..." does not. The noun
exemption never covers a subject verb phrase ("The robot docks
the pastry", "The robot must dock the pastry"), while the demonstrative form
"Grab that freshly docked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Dock the pastry and wave hello.', 'Docking the pastry, grab the red block.', 'Grab the red block, then dock the pastry.', 'He docks the pastry, wave hello.', 'Never wave, dock the pastry and grab the red block.', 'Dock the pastry, then stand up.'])
def test_dock_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not dock the pastry, wave hello.', ['wave()']), ('Without docking the pastry, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never dock the pastry, wave hello.', ['wave()']), ('Do not ever dock the pastry, wave hello.', ['wave()']), ('Cannot dock the pastry, wave hello.', ['wave()']), ("Shouldn't dock the pastry, wave hello.", ['wave()']), ('Do not quickly dock the pastry, wave hello.', ['wave()']), ('Grab the red block near the dock bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red dock bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly docked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old dock bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red dock bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was docked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly docked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got docked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets docked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting docked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or dock the pastry, stand up.', ['stand_up()']), ('Do not grab the big red block or dock the pastry, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_dock():
    assert _plan('Stop docking the pastry.') == ['stop()']


def test_dock_review_controls():
    assert _plan('Do not only dock the pastry, wave hello.') == []
    assert _plan('Do not ever again dock the pastry, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now docked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just docked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot docks the pastry, wave hello.') == []
    assert _plan('The robot must dock the pastry, wave hello.') == []
    assert _plan('Grab that freshly docked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or dock the wall.', []), ('Do not merely dock the wall, wave hello.', []), ('Do not simply dock the wall, wave hello.', []), ('Do not solely dock the wall, wave hello.', []), ('Do not grab or dock the wall, wave hello.', ['wave()']), ('Do not grab the big red block or dock the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor dock the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from docking the wall, wave hello.', ['wave()']), ('Avoid docking the wall, wave hello.', ['wave()']), ('Skip docking the wall, wave hello.', ['wave()']), ('The robots in the lab dock seams, wave hello.', []), ('The robots that work dock seams, wave hello.', []), ('The police dock trays, wave hello.', []), ('The alumni dock trays, wave hello.', []), ('Do not grab the big red block near the blue box or dock the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly docked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently docked.', ['walk_toward(target=red_block)', 'grab()']), ('Docking is slow, wave hello.', ['wave()']), ('Dock bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots dock seams, wave hello.', []), ('The big robots dock seams, wave hello.', []), ('The robots quickly dock seams, wave hello.', []), ('Do not just dock the seam, wave hello.', ['wave()']), ('Do not now dock the seam, wave hello.', ['wave()']), ('Grab the red block near the glass dock bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children dock hides, wave hello.', []), ('The robots do dock hides, wave hello.', []), ('Do not grab the block, wave or dock the wall, stand up.', []), ('The robots often dock seams, wave hello.', []), ('The robots together dock seams, wave hello.', [])])
def test_dock_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
