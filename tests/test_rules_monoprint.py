"""Monoprint instruction must not plan the rest and report success.

No whitelist skill can monoprint, so planning the rest of the instruction
would seal a successful episode for monoprinting that never happened. The
planner must return no plan instead, while negated ("do not monoprint",
"without monoprinting", coordinated "do not grab or monoprint"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old monoprint bin", "my red monoprint bin", "the freshly monoprinted red block") --
and passive descriptions ("the red block that was monoprinted", "was just
monoprinted", "that got monoprinted", "that is getting monoprinted") plan exactly as
before, and stop still wins. "Do not only monoprint ..." stays an
instruction; "do not ever again monoprint ..." does not. The noun
exemption never covers a subject verb phrase ("The robot monoprints
the sheet", "The robot must monoprint the sheet"), while the demonstrative form
"Grab that freshly monoprinted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Monoprint the sheet and wave hello.', 'Monoprinting the sheet, grab the red block.', 'Grab the red block, then monoprint the sheet.', 'He monoprints the sheet, wave hello.', 'Never wave, monoprint the sheet and grab the red block.', 'Monoprint the sheet, then stand up.'])
def test_monoprint_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not monoprint the sheet, wave hello.', ['wave()']), ('Without monoprinting the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never monoprint the sheet, wave hello.', ['wave()']), ('Do not ever monoprint the sheet, wave hello.', ['wave()']), ('Cannot monoprint the sheet, wave hello.', ['wave()']), ("Shouldn't monoprint the sheet, wave hello.", ['wave()']), ('Do not quickly monoprint the sheet, wave hello.', ['wave()']), ('Grab the red block near the monoprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red monoprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly monoprinted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old monoprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red monoprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was monoprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly monoprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got monoprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets monoprinted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting monoprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or monoprint the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or monoprint the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_monoprint():
    assert _plan('Stop monoprinting the sheet.') == ['stop()']


def test_monoprint_review_controls():
    assert _plan('Do not only monoprint the sheet, wave hello.') == []
    assert _plan('Do not ever again monoprint the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now monoprinted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just monoprinted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot monoprints the sheet, wave hello.') == []
    assert _plan('The robot must monoprint the sheet, wave hello.') == []
    assert _plan('Grab that freshly monoprinted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or monoprint the wall.', []), ('Do not merely monoprint the wall, wave hello.', []), ('Do not simply monoprint the wall, wave hello.', []), ('Do not solely monoprint the wall, wave hello.', []), ('Grab the red block, neither wave nor monoprint the wall.', ['wave()']), ('Refrain from monoprinting the wall, wave hello.', ['wave()']), ('Avoid monoprinting the wall, wave hello.', ['wave()']), ('Skip monoprinting the wall, wave hello.', ['wave()']), ('The robots in the lab monoprint seams, wave hello.', []), ('The robots that work monoprint seams, wave hello.', []), ('The police monoprint trays, wave hello.', []), ('The alumni monoprint trays, wave hello.', []), ('Do not grab the big red block near the blue box or monoprint the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly monoprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently monoprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Monoprinting is slow, wave hello.', ['wave()']), ('Monoprint bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots monoprint seams, wave hello.', []), ('The big robots monoprint seams, wave hello.', []), ('The robots quickly monoprint seams, wave hello.', []), ('Do not just monoprint the seam, wave hello.', ['wave()']), ('Do not now monoprint the seam, wave hello.', ['wave()']), ('Grab the red block near the glass monoprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children monoprint hides, wave hello.', []), ('The robots do monoprint hides, wave hello.', []), ('Do not grab the block, wave or monoprint the wall, stand up.', []), ('The robots often monoprint seams, wave hello.', []), ('The robots together monoprint seams, wave hello.', [])])
def test_monoprint_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
