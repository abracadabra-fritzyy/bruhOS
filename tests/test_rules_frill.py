"""Frill instruction must not plan the rest and report success.

No whitelist skill can frill, so planning the rest of the instruction
would seal a successful episode for frilling that never happened. The
planner must return no plan instead, while negated ("do not frill",
"without frilling", coordinated "do not grab or frill"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
frill bin", "my red frill bin", "the freshly frilled red block") --
and passive descriptions ("the red block that was frilled", "was just
frilled", "that got frilled", "that is getting frilled") plan exactly as
before, and stop still wins. "Do not only frill ..." stays an
instruction; "do not ever again frill ..." does not.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Frill the dress and wave hello.', 'Frilling the dress, grab the red block.', 'Grab the red block, then frill the dress.', 'He frills the dress, wave hello.', 'Never wave, frill the dress and grab the red block.', 'Frill the dress, then stand up.'])
def test_frill_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not frill the dress, wave hello.', ['wave()']), ('Without frilling the dress, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never frill the dress, wave hello.', ['wave()']), ('Do not ever frill the dress, wave hello.', ['wave()']), ('Cannot frill the dress, wave hello.', ['wave()']), ("Shouldn't frill the dress, wave hello.", ['wave()']), ('Do not quickly frill the dress, wave hello.', ['wave()']), ('Grab the red block near the frill bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red frill bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly frilled red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new frill bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red frill bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was frilled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly frilled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got frilled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets frilled every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting frilled.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or frill the dress, stand up.', ['stand_up()']), ('Do not grab the big red block or frill the dress, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_frill():
    assert _plan('Stop frilling the dress.') == ['stop()']


def test_frill_review_controls():
    assert _plan('Do not only frill the dress, wave hello.') == []
    assert _plan('Do not ever again frill the dress, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright frill bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now frilled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just frilled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got frilled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Never again frill the dress, wave hello.') == ['wave()']


@pytest.mark.parametrize("text,expected", [('The robot frills the vest, wave hello.', []), ('The robot must frill the vest, wave hello.', []), ('My robot frills the vest, wave hello.', []), ('Grab that freshly frilled red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again frill the vest, wave hello.', ['wave()']), ('Do not only frill the vest, wave hello.', []), ('Grab the red block near the big shiny new red frill bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just frilled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now frilled.', ['walk_toward(target=red_block)', 'grab()'])])
def test_frill_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or frill the wall.', []), ('Do not merely frill the wall, wave hello.', []), ('Do not simply frill the wall, wave hello.', []), ('Do not grab or frill the wall, wave hello.', ['wave()']), ('Do not grab the big red block or frill the wall, wave hello.', ['wave()']), ('The robots frill seams, wave hello.', []), ('The big robots frill seams, wave hello.', []), ('The robots quickly frill seams, wave hello.', []), ('Do not just frill the seam, wave hello.', ['wave()']), ('Do not now frill the seam, wave hello.', ['wave()']), ('Grab the red block near the glass frill bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_frill_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
