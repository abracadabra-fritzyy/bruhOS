"""Rack instruction must not plan the rest and report success.

No whitelist skill can rack, so planning the rest of the instruction
would seal a successful episode for racking that never happened. The
planner must return no plan instead, while negated ("do not rack",
"without racking", coordinated "do not grab or rack"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old rack bin", "my red rack bin", "the freshly racked red block") --
and passive descriptions ("the red block that was racked", "was just
racked", "that got racked", "that is getting racked") plan exactly as
before, and stop still wins. "Do not only rack ..." stays an
instruction; "do not ever again rack ..." does not. The noun
exemption never covers a subject verb phrase ("The robot racks
the wine", "The robot must rack the wine"), while the demonstrative form
"Grab that freshly racked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Rack the wine and wave hello.', 'Racking the wine, grab the red block.', 'Grab the red block, then rack the wine.', 'He racks the wine, wave hello.', 'Never wave, rack the wine and grab the red block.', 'Rack the wine, then stand up.'])
def test_rack_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not rack the wine, wave hello.', ['wave()']), ('Without racking the wine, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never rack the wine, wave hello.', ['wave()']), ('Do not ever rack the wine, wave hello.', ['wave()']), ('Cannot rack the wine, wave hello.', ['wave()']), ("Shouldn't rack the wine, wave hello.", ['wave()']), ('Do not quickly rack the wine, wave hello.', ['wave()']), ('Grab the red block near the rack bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red rack bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly racked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old rack bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red rack bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was racked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly racked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got racked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets racked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting racked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or rack the wine, stand up.', ['stand_up()']), ('Do not grab the big red block or rack the wine, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_rack():
    assert _plan('Stop racking the wine.') == ['stop()']


def test_rack_review_controls():
    assert _plan('Do not only rack the wine, wave hello.') == []
    assert _plan('Do not ever again rack the wine, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now racked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just racked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot racks the wine, wave hello.') == []
    assert _plan('The robot must rack the wine, wave hello.') == []
    assert _plan('Grab that freshly racked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or rack the wall.', []), ('Do not merely rack the wall, wave hello.', []), ('Do not simply rack the wall, wave hello.', []), ('Do not solely rack the wall, wave hello.', []), ('Grab the red block, neither wave nor rack the wall.', ['wave()']), ('Refrain from racking the wall, wave hello.', ['wave()']), ('Avoid racking the wall, wave hello.', ['wave()']), ('Skip racking the wall, wave hello.', ['wave()']), ('The robots in the lab rack seams, wave hello.', []), ('The robots that work rack seams, wave hello.', []), ('The police rack trays, wave hello.', []), ('The alumni rack trays, wave hello.', []), ('Do not grab the big red block near the blue box or rack the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly racked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently racked.', ['walk_toward(target=red_block)', 'grab()']), ('Racking is slow, wave hello.', ['wave()']), ('Rack bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots rack seams, wave hello.', []), ('The big robots rack seams, wave hello.', []), ('The robots quickly rack seams, wave hello.', []), ('Do not just rack the seam, wave hello.', ['wave()']), ('Do not now rack the seam, wave hello.', ['wave()']), ('Grab the red block near the glass rack bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children rack hides, wave hello.', []), ('The robots do rack hides, wave hello.', []), ('Do not grab the block, wave or rack the wall, stand up.', []), ('The robots often rack seams, wave hello.', []), ('The robots together rack seams, wave hello.', [])])
def test_rack_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
