"""Tooth instruction must not plan the rest and report success.

No whitelist skill can tooth, so planning the rest of the instruction
would seal a successful episode for toothing that never happened. The
planner must return no plan instead, while negated ("do not tooth",
"without toothing", coordinated "do not grab or tooth"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tooth bin", "my red tooth bin", "the freshly toothed red block") --
and passive descriptions ("the red block that was toothed", "was just
toothed", "that got toothed", "that is getting toothed") plan exactly as
before, and stop still wins. "Do not only tooth ..." stays an
instruction; "do not ever again tooth ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tooths
the surface", "The robot must tooth the surface"), while the demonstrative form
"Grab that freshly toothed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tooth the surface and wave hello.', 'Toothing the surface, grab the red block.', 'Grab the red block, then tooth the surface.', 'He tooths the surface, wave hello.', 'Never wave, tooth the surface and grab the red block.', 'Tooth the surface, then stand up.'])
def test_tooth_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tooth the surface, wave hello.', ['wave()']), ('Without toothing the surface, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tooth the surface, wave hello.', ['wave()']), ('Do not ever tooth the surface, wave hello.', ['wave()']), ('Cannot tooth the surface, wave hello.', ['wave()']), ("Shouldn't tooth the surface, wave hello.", ['wave()']), ('Do not quickly tooth the surface, wave hello.', ['wave()']), ('Grab the red block near the tooth bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tooth bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly toothed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tooth bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tooth bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was toothed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly toothed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got toothed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets toothed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting toothed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tooth the surface, stand up.', ['stand_up()']), ('Do not grab the big red block or tooth the surface, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tooth():
    assert _plan('Stop toothing the surface.') == ['stop()']


def test_tooth_review_controls():
    assert _plan('Do not only tooth the surface, wave hello.') == []
    assert _plan('Do not ever again tooth the surface, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now toothed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just toothed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tooths the surface, wave hello.') == []
    assert _plan('The robot must tooth the surface, wave hello.') == []
    assert _plan('Grab that freshly toothed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tooth the wall.', []), ('Do not merely tooth the wall, wave hello.', []), ('Do not simply tooth the wall, wave hello.', []), ('Do not solely tooth the wall, wave hello.', []), ('Grab the red block, neither wave nor tooth the wall.', ['wave()']), ('Refrain from toothing the wall, wave hello.', ['wave()']), ('Avoid toothing the wall, wave hello.', ['wave()']), ('Skip toothing the wall, wave hello.', ['wave()']), ('The robots in the lab tooth seams, wave hello.', []), ('The robots that work tooth seams, wave hello.', []), ('The police tooth trays, wave hello.', []), ('The alumni tooth trays, wave hello.', []), ('Do not grab the big red block near the blue box or tooth the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly toothed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently toothed.', ['walk_toward(target=red_block)', 'grab()']), ('Toothing is slow, wave hello.', ['wave()']), ('Tooth bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tooth seams, wave hello.', []), ('The big robots tooth seams, wave hello.', []), ('The robots quickly tooth seams, wave hello.', []), ('Do not just tooth the seam, wave hello.', ['wave()']), ('Do not now tooth the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tooth bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tooth hides, wave hello.', []), ('The robots do tooth hides, wave hello.', []), ('Do not grab the block, wave or tooth the wall, stand up.', []), ('The robots often tooth seams, wave hello.', []), ('The robots together tooth seams, wave hello.', [])])
def test_tooth_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
