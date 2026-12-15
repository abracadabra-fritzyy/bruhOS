"""Slipcast instruction must not plan the rest and report success.

No whitelist skill can slipcast, so planning the rest of the instruction
would seal a successful episode for slipcasting that never happened. The
planner must return no plan instead, while negated ("do not slipcast",
"without slipcasting", coordinated "do not grab or slipcast"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old slipcast bin", "my red slipcast bin", "the freshly slipcast red block") --
and passive descriptions ("the red block that was slipcast", "was just
slipcast", "that got slipcast", "that is getting slipcast") plan exactly as
before, and stop still wins. "Do not only slipcast ..." stays an
instruction; "do not ever again slipcast ..." does not. The noun
exemption never covers a subject verb phrase ("The robot slipcasts
the mold", "The robot must slipcast the mold"), while the demonstrative form
"Grab that freshly slipcast red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Slipcast the mold and wave hello.', 'Slipcasting the mold, grab the red block.', 'Grab the red block, then slipcast the mold.', 'He slipcasts the mold, wave hello.', 'Never wave, slipcast the mold and grab the red block.', 'Slipcast the mold, then stand up.'])
def test_slipcast_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not slipcast the mold, wave hello.', ['wave()']), ('Without slipcasting the mold, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never slipcast the mold, wave hello.', ['wave()']), ('Do not ever slipcast the mold, wave hello.', ['wave()']), ('Cannot slipcast the mold, wave hello.', ['wave()']), ("Shouldn't slipcast the mold, wave hello.", ['wave()']), ('Do not quickly slipcast the mold, wave hello.', ['wave()']), ('Grab the red block near the slipcast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red slipcast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly slipcast red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old slipcast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red slipcast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was slipcast.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly slipcast.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got slipcast.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets slipcast every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting slipcast.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or slipcast the mold, stand up.', ['stand_up()']), ('Do not grab the big red block or slipcast the mold, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_slipcast():
    assert _plan('Stop slipcasting the mold.') == ['stop()']


def test_slipcast_review_controls():
    assert _plan('Do not only slipcast the mold, wave hello.') == []
    assert _plan('Do not ever again slipcast the mold, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now slipcast.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just slipcast.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot slipcasts the mold, wave hello.') == []
    assert _plan('The robot must slipcast the mold, wave hello.') == []
    assert _plan('Grab that freshly slipcast red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or slipcast the wall.', []), ('Do not merely slipcast the wall, wave hello.', []), ('Do not simply slipcast the wall, wave hello.', []), ('Do not solely slipcast the wall, wave hello.', []), ('Grab the red block, neither wave nor slipcast the wall.', ['wave()']), ('Refrain from slipcasting the wall, wave hello.', ['wave()']), ('Avoid slipcasting the wall, wave hello.', ['wave()']), ('Skip slipcasting the wall, wave hello.', ['wave()']), ('The robots in the lab slipcast seams, wave hello.', []), ('The robots that work slipcast seams, wave hello.', []), ('The police slipcast trays, wave hello.', []), ('The alumni slipcast trays, wave hello.', []), ('Do not grab the big red block near the blue box or slipcast the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly slipcast.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently slipcast.', ['walk_toward(target=red_block)', 'grab()']), ('Slipcasting is slow, wave hello.', ['wave()']), ('Slipcast bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots slipcast seams, wave hello.', []), ('The big robots slipcast seams, wave hello.', []), ('The robots quickly slipcast seams, wave hello.', []), ('Do not just slipcast the seam, wave hello.', ['wave()']), ('Do not now slipcast the seam, wave hello.', ['wave()']), ('Grab the red block near the glass slipcast bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children slipcast hides, wave hello.', []), ('The robots do slipcast hides, wave hello.', []), ('Do not grab the block, wave or slipcast the wall, stand up.', []), ('The robots often slipcast seams, wave hello.', []), ('The robots together slipcast seams, wave hello.', [])])
def test_slipcast_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
