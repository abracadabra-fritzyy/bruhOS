"""Limewash instruction must not plan the rest and report success.

No whitelist skill can limewash, so planning the rest of the instruction
would seal a successful episode for limewashing that never happened. The
planner must return no plan instead, while negated ("do not limewash",
"without limewashing", coordinated "do not grab or limewash"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old limewash bin", "my red limewash bin", "the freshly limewashed red block") --
and passive descriptions ("the red block that was limewashed", "was just
limewashed", "that got limewashed", "that is getting limewashed") plan exactly as
before, and stop still wins. "Do not only limewash ..." stays an
instruction; "do not ever again limewash ..." does not. The noun
exemption never covers a subject verb phrase ("The robot limewashes
the wall", "The robot must limewash the wall"), while the demonstrative form
"Grab that freshly limewashed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Limewash the wall and wave hello.', 'Limewashing the wall, grab the red block.', 'Grab the red block, then limewash the wall.', 'He limewashes the wall, wave hello.', 'Never wave, limewash the wall and grab the red block.', 'Limewash the wall, then stand up.'])
def test_limewash_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not limewash the wall, wave hello.', ['wave()']), ('Without limewashing the wall, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never limewash the wall, wave hello.', ['wave()']), ('Do not ever limewash the wall, wave hello.', ['wave()']), ('Cannot limewash the wall, wave hello.', ['wave()']), ("Shouldn't limewash the wall, wave hello.", ['wave()']), ('Do not quickly limewash the wall, wave hello.', ['wave()']), ('Grab the red block near the limewash bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red limewash bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly limewashed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old limewash bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red limewash bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was limewashed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly limewashed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got limewashed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets limewashed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting limewashed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or limewash the wall, stand up.', ['stand_up()']), ('Do not grab the big red block or limewash the wall, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_limewash():
    assert _plan('Stop limewashing the wall.') == ['stop()']


def test_limewash_review_controls():
    assert _plan('Do not only limewash the wall, wave hello.') == []
    assert _plan('Do not ever again limewash the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now limewashed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just limewashed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot limewashes the wall, wave hello.') == []
    assert _plan('The robot must limewash the wall, wave hello.') == []
    assert _plan('Grab that freshly limewashed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or limewash the wall.', []), ('Do not merely limewash the wall, wave hello.', []), ('Do not simply limewash the wall, wave hello.', []), ('Do not solely limewash the wall, wave hello.', []), ('Grab the red block, neither wave nor limewash the wall.', ['wave()']), ('Refrain from limewashing the wall, wave hello.', ['wave()']), ('Avoid limewashing the wall, wave hello.', ['wave()']), ('Skip limewashing the wall, wave hello.', ['wave()']), ('The robots in the lab limewash seams, wave hello.', []), ('The robots that work limewash seams, wave hello.', []), ('The police limewash trays, wave hello.', []), ('The alumni limewash trays, wave hello.', []), ('Do not grab the big red block near the blue box or limewash the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly limewashed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently limewashed.', ['walk_toward(target=red_block)', 'grab()']), ('Limewashing is slow, wave hello.', ['wave()']), ('Limewash bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots limewash seams, wave hello.', []), ('The big robots limewash seams, wave hello.', []), ('The robots quickly limewash seams, wave hello.', []), ('Do not just limewash the seam, wave hello.', ['wave()']), ('Do not now limewash the seam, wave hello.', ['wave()']), ('Grab the red block near the glass limewash bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children limewash hides, wave hello.', []), ('The robots do limewash hides, wave hello.', []), ('Do not grab the block, wave or limewash the wall, stand up.', []), ('The robots often limewash seams, wave hello.', []), ('The robots together limewash seams, wave hello.', [])])
def test_limewash_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
