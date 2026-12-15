"""Pleach instruction must not plan the rest and report success.

No whitelist skill can pleach, so planning the rest of the instruction
would seal a successful episode for pleaching that never happened. The
planner must return no plan instead, while negated ("do not pleach",
"without pleaching", coordinated "do not grab or pleach"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old pleach bin", "my red pleach bin", "the freshly pleached red block") --
and passive descriptions ("the red block that was pleached", "was just
pleached", "that got pleached", "that is getting pleached") plan exactly as
before, and stop still wins. "Do not only pleach ..." stays an
instruction; "do not ever again pleach ..." does not. The noun
exemption never covers a subject verb phrase ("The robot pleaches
the hedge", "The robot must pleach the hedge"), while the demonstrative form
"Grab that freshly pleached red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Pleach the hedge and wave hello.', 'Pleaching the hedge, grab the red block.', 'Grab the red block, then pleach the hedge.', 'He pleaches the hedge, wave hello.', 'Never wave, pleach the hedge and grab the red block.', 'Pleach the hedge, then stand up.'])
def test_pleach_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not pleach the hedge, wave hello.', ['wave()']), ('Without pleaching the hedge, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never pleach the hedge, wave hello.', ['wave()']), ('Do not ever pleach the hedge, wave hello.', ['wave()']), ('Cannot pleach the hedge, wave hello.', ['wave()']), ("Shouldn't pleach the hedge, wave hello.", ['wave()']), ('Do not quickly pleach the hedge, wave hello.', ['wave()']), ('Grab the red block near the pleach bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red pleach bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly pleached red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old pleach bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red pleach bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was pleached.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly pleached.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got pleached.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets pleached every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting pleached.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or pleach the hedge, stand up.', ['stand_up()']), ('Do not grab the big red block or pleach the hedge, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_pleach():
    assert _plan('Stop pleaching the hedge.') == ['stop()']


def test_pleach_review_controls():
    assert _plan('Do not only pleach the hedge, wave hello.') == []
    assert _plan('Do not ever again pleach the hedge, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now pleached.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just pleached.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot pleaches the hedge, wave hello.') == []
    assert _plan('The robot must pleach the hedge, wave hello.') == []
    assert _plan('Grab that freshly pleached red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or pleach the wall.', []), ('Do not merely pleach the wall, wave hello.', []), ('Do not simply pleach the wall, wave hello.', []), ('Do not solely pleach the wall, wave hello.', []), ('Grab the red block, neither wave nor pleach the wall.', ['wave()']), ('Refrain from pleaching the wall, wave hello.', ['wave()']), ('Avoid pleaching the wall, wave hello.', ['wave()']), ('Skip pleaching the wall, wave hello.', ['wave()']), ('The robots in the lab pleach seams, wave hello.', []), ('The robots that work pleach seams, wave hello.', []), ('The police pleach trays, wave hello.', []), ('The alumni pleach trays, wave hello.', []), ('Do not grab the big red block near the blue box or pleach the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly pleached.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently pleached.', ['walk_toward(target=red_block)', 'grab()']), ('Pleaching is slow, wave hello.', ['wave()']), ('Pleach bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots pleach seams, wave hello.', []), ('The big robots pleach seams, wave hello.', []), ('The robots quickly pleach seams, wave hello.', []), ('Do not just pleach the seam, wave hello.', ['wave()']), ('Do not now pleach the seam, wave hello.', ['wave()']), ('Grab the red block near the glass pleach bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children pleach hides, wave hello.', []), ('The robots do pleach hides, wave hello.', []), ('Do not grab the block, wave or pleach the wall, stand up.', []), ('The robots often pleach seams, wave hello.', []), ('The robots together pleach seams, wave hello.', [])])
def test_pleach_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
