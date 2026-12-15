"""Frenchpolish instruction must not plan the rest and report success.

No whitelist skill can frenchpolish, so planning the rest of the instruction
would seal a successful episode for frenchpolishing that never happened. The
planner must return no plan instead, while negated ("do not frenchpolish",
"without frenchpolishing", coordinated "do not grab or frenchpolish"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old frenchpolish bin", "my red frenchpolish bin", "the freshly frenchpolished red block") --
and passive descriptions ("the red block that was frenchpolished", "was just
frenchpolished", "that got frenchpolished", "that is getting frenchpolished") plan exactly as
before, and stop still wins. "Do not only frenchpolish ..." stays an
instruction; "do not ever again frenchpolish ..." does not. The noun
exemption never covers a subject verb phrase ("The robot frenchpolishes
the table", "The robot must frenchpolish the table"), while the demonstrative form
"Grab that freshly frenchpolished red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Frenchpolish the table and wave hello.', 'Frenchpolishing the table, grab the red block.', 'Grab the red block, then frenchpolish the table.', 'He frenchpolishes the table, wave hello.', 'Never wave, frenchpolish the table and grab the red block.', 'Frenchpolish the table, then stand up.'])
def test_frenchpolish_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not frenchpolish the table, wave hello.', ['wave()']), ('Without frenchpolishing the table, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never frenchpolish the table, wave hello.', ['wave()']), ('Do not ever frenchpolish the table, wave hello.', ['wave()']), ('Cannot frenchpolish the table, wave hello.', ['wave()']), ("Shouldn't frenchpolish the table, wave hello.", ['wave()']), ('Do not quickly frenchpolish the table, wave hello.', ['wave()']), ('Grab the red block near the frenchpolish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red frenchpolish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly frenchpolished red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old frenchpolish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red frenchpolish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was frenchpolished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly frenchpolished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got frenchpolished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets frenchpolished every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting frenchpolished.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or frenchpolish the table, stand up.', ['stand_up()']), ('Do not grab the big red block or frenchpolish the table, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_frenchpolish():
    assert _plan('Stop frenchpolishing the table.') == ['stop()']


def test_frenchpolish_review_controls():
    assert _plan('Do not only frenchpolish the table, wave hello.') == []
    assert _plan('Do not ever again frenchpolish the table, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now frenchpolished.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just frenchpolished.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot frenchpolishes the table, wave hello.') == []
    assert _plan('The robot must frenchpolish the table, wave hello.') == []
    assert _plan('Grab that freshly frenchpolished red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or frenchpolish the wall.', []), ('Do not merely frenchpolish the wall, wave hello.', []), ('Do not simply frenchpolish the wall, wave hello.', []), ('Do not solely frenchpolish the wall, wave hello.', []), ('Grab the red block, neither wave nor frenchpolish the wall.', ['wave()']), ('Refrain from frenchpolishing the wall, wave hello.', ['wave()']), ('Avoid frenchpolishing the wall, wave hello.', ['wave()']), ('Skip frenchpolishing the wall, wave hello.', ['wave()']), ('The robots in the lab frenchpolish seams, wave hello.', []), ('The robots that work frenchpolish seams, wave hello.', []), ('The police frenchpolish trays, wave hello.', []), ('The alumni frenchpolish trays, wave hello.', []), ('Do not grab the big red block near the blue box or frenchpolish the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly frenchpolished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently frenchpolished.', ['walk_toward(target=red_block)', 'grab()']), ('Frenchpolishing is slow, wave hello.', ['wave()']), ('Frenchpolish bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots frenchpolish seams, wave hello.', []), ('The big robots frenchpolish seams, wave hello.', []), ('The robots quickly frenchpolish seams, wave hello.', []), ('Do not just frenchpolish the seam, wave hello.', ['wave()']), ('Do not now frenchpolish the seam, wave hello.', ['wave()']), ('Grab the red block near the glass frenchpolish bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children frenchpolish hides, wave hello.', []), ('The robots do frenchpolish hides, wave hello.', []), ('Do not grab the block, wave or frenchpolish the wall, stand up.', []), ('The robots often frenchpolish seams, wave hello.', []), ('The robots together frenchpolish seams, wave hello.', [])])
def test_frenchpolish_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
