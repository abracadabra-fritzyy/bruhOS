"""Intaglio instruction must not plan the rest and report success.

No whitelist skill can intaglio, so planning the rest of the instruction
would seal a successful episode for intaglioing that never happened. The
planner must return no plan instead, while negated ("do not intaglio",
"without intaglioing", coordinated "do not grab or intaglio"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old intaglio bin", "my red intaglio bin", "the freshly intaglioed red block") --
and passive descriptions ("the red block that was intaglioed", "was just
intaglioed", "that got intaglioed", "that is getting intaglioed") plan exactly as
before, and stop still wins. "Do not only intaglio ..." stays an
instruction; "do not ever again intaglio ..." does not. The noun
exemption never covers a subject verb phrase ("The robot intaglios
the plate", "The robot must intaglio the plate"), while the demonstrative form
"Grab that freshly intaglioed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Intaglio the plate and wave hello.', 'Intaglioing the plate, grab the red block.', 'Grab the red block, then intaglio the plate.', 'He intaglios the plate, wave hello.', 'Never wave, intaglio the plate and grab the red block.', 'Intaglio the plate, then stand up.'])
def test_intaglio_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not intaglio the plate, wave hello.', ['wave()']), ('Without intaglioing the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never intaglio the plate, wave hello.', ['wave()']), ('Do not ever intaglio the plate, wave hello.', ['wave()']), ('Cannot intaglio the plate, wave hello.', ['wave()']), ("Shouldn't intaglio the plate, wave hello.", ['wave()']), ('Do not quickly intaglio the plate, wave hello.', ['wave()']), ('Grab the red block near the intaglio bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red intaglio bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly intaglioed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old intaglio bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red intaglio bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was intaglioed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly intaglioed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got intaglioed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets intaglioed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting intaglioed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or intaglio the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or intaglio the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_intaglio():
    assert _plan('Stop intaglioing the plate.') == ['stop()']


def test_intaglio_review_controls():
    assert _plan('Do not only intaglio the plate, wave hello.') == []
    assert _plan('Do not ever again intaglio the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now intaglioed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just intaglioed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot intaglios the plate, wave hello.') == []
    assert _plan('The robot must intaglio the plate, wave hello.') == []
    assert _plan('Grab that freshly intaglioed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or intaglio the wall.', []), ('Do not merely intaglio the wall, wave hello.', []), ('Do not simply intaglio the wall, wave hello.', []), ('Do not solely intaglio the wall, wave hello.', []), ('Grab the red block, neither wave nor intaglio the wall.', ['wave()']), ('Refrain from intaglioing the wall, wave hello.', ['wave()']), ('Avoid intaglioing the wall, wave hello.', ['wave()']), ('Skip intaglioing the wall, wave hello.', ['wave()']), ('The robots in the lab intaglio seams, wave hello.', []), ('The robots that work intaglio seams, wave hello.', []), ('The police intaglio trays, wave hello.', []), ('The alumni intaglio trays, wave hello.', []), ('Do not grab the big red block near the blue box or intaglio the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly intaglioed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently intaglioed.', ['walk_toward(target=red_block)', 'grab()']), ('Intaglioing is slow, wave hello.', ['wave()']), ('Intaglio bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots intaglio seams, wave hello.', []), ('The big robots intaglio seams, wave hello.', []), ('The robots quickly intaglio seams, wave hello.', []), ('Do not just intaglio the seam, wave hello.', ['wave()']), ('Do not now intaglio the seam, wave hello.', ['wave()']), ('Grab the red block near the glass intaglio bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children intaglio hides, wave hello.', []), ('The robots do intaglio hides, wave hello.', []), ('Do not grab the block, wave or intaglio the wall, stand up.', []), ('The robots often intaglio seams, wave hello.', []), ('The robots together intaglio seams, wave hello.', [])])
def test_intaglio_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
