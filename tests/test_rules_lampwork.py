"""Lampwork instruction must not plan the rest and report success.

No whitelist skill can lampwork, so planning the rest of the instruction
would seal a successful episode for lampworking that never happened. The
planner must return no plan instead, while negated ("do not lampwork",
"without lampworking", coordinated "do not grab or lampwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old lampwork bin", "my red lampwork bin", "the freshly lampworked red block") --
and passive descriptions ("the red block that was lampworked", "was just
lampworked", "that got lampworked", "that is getting lampworked") plan exactly as
before, and stop still wins. "Do not only lampwork ..." stays an
instruction; "do not ever again lampwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot lampworks
the bead", "The robot must lampwork the bead"), while the demonstrative form
"Grab that freshly lampworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Lampwork the bead and wave hello.', 'Lampworking the bead, grab the red block.', 'Grab the red block, then lampwork the bead.', 'He lampworks the bead, wave hello.', 'Never wave, lampwork the bead and grab the red block.', 'Lampwork the bead, then stand up.'])
def test_lampwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not lampwork the bead, wave hello.', ['wave()']), ('Without lampworking the bead, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never lampwork the bead, wave hello.', ['wave()']), ('Do not ever lampwork the bead, wave hello.', ['wave()']), ('Cannot lampwork the bead, wave hello.', ['wave()']), ("Shouldn't lampwork the bead, wave hello.", ['wave()']), ('Do not quickly lampwork the bead, wave hello.', ['wave()']), ('Grab the red block near the lampwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red lampwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly lampworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old lampwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red lampwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was lampworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly lampworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got lampworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets lampworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting lampworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or lampwork the bead, stand up.', ['stand_up()']), ('Do not grab the big red block or lampwork the bead, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_lampwork():
    assert _plan('Stop lampworking the bead.') == ['stop()']


def test_lampwork_review_controls():
    assert _plan('Do not only lampwork the bead, wave hello.') == []
    assert _plan('Do not ever again lampwork the bead, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now lampworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just lampworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot lampworks the bead, wave hello.') == []
    assert _plan('The robot must lampwork the bead, wave hello.') == []
    assert _plan('Grab that freshly lampworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or lampwork the wall.', []), ('Do not merely lampwork the wall, wave hello.', []), ('Do not simply lampwork the wall, wave hello.', []), ('Do not solely lampwork the wall, wave hello.', []), ('Grab the red block, neither wave nor lampwork the wall.', ['wave()']), ('Refrain from lampworking the wall, wave hello.', ['wave()']), ('Avoid lampworking the wall, wave hello.', ['wave()']), ('Skip lampworking the wall, wave hello.', ['wave()']), ('The robots in the lab lampwork seams, wave hello.', []), ('The robots that work lampwork seams, wave hello.', []), ('The police lampwork trays, wave hello.', []), ('The alumni lampwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or lampwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly lampworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently lampworked.', ['walk_toward(target=red_block)', 'grab()']), ('Lampworking is slow, wave hello.', ['wave()']), ('Lampwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots lampwork seams, wave hello.', []), ('The big robots lampwork seams, wave hello.', []), ('The robots quickly lampwork seams, wave hello.', []), ('Do not just lampwork the seam, wave hello.', ['wave()']), ('Do not now lampwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass lampwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children lampwork hides, wave hello.', []), ('The robots do lampwork hides, wave hello.', []), ('Do not grab the block, wave or lampwork the wall, stand up.', []), ('The robots often lampwork seams, wave hello.', []), ('The robots together lampwork seams, wave hello.', [])])
def test_lampwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
