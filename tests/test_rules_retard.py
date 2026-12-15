"""Retard instruction must not plan the rest and report success.

No whitelist skill can retard, so planning the rest of the instruction
would seal a successful episode for retarding that never happened. The
planner must return no plan instead, while negated ("do not retard",
"without retarding", coordinated "do not grab or retard"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old retard bin", "my red retard bin", "the freshly retarded red block") --
and passive descriptions ("the red block that was retarded", "was just
retarded", "that got retarded", "that is getting retarded") plan exactly as
before, and stop still wins. "Do not only retard ..." stays an
instruction; "do not ever again retard ..." does not. The noun
exemption never covers a subject verb phrase ("The robot retards
the dough", "The robot must retard the dough"), while the demonstrative form
"Grab that freshly retarded red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Retard the dough and wave hello.', 'Retarding the dough, grab the red block.', 'Grab the red block, then retard the dough.', 'He retards the dough, wave hello.', 'Never wave, retard the dough and grab the red block.', 'Retard the dough, then stand up.'])
def test_retard_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not retard the dough, wave hello.', ['wave()']), ('Without retarding the dough, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never retard the dough, wave hello.', ['wave()']), ('Do not ever retard the dough, wave hello.', ['wave()']), ('Cannot retard the dough, wave hello.', ['wave()']), ("Shouldn't retard the dough, wave hello.", ['wave()']), ('Do not quickly retard the dough, wave hello.', ['wave()']), ('Grab the red block near the retard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red retard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly retarded red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old retard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red retard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was retarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly retarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got retarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets retarded every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting retarded.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or retard the dough, stand up.', ['stand_up()']), ('Do not grab the big red block or retard the dough, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_retard():
    assert _plan('Stop retarding the dough.') == ['stop()']


def test_retard_review_controls():
    assert _plan('Do not only retard the dough, wave hello.') == []
    assert _plan('Do not ever again retard the dough, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now retarded.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just retarded.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot retards the dough, wave hello.') == []
    assert _plan('The robot must retard the dough, wave hello.') == []
    assert _plan('Grab that freshly retarded red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or retard the wall.', []), ('Do not merely retard the wall, wave hello.', []), ('Do not simply retard the wall, wave hello.', []), ('Do not solely retard the wall, wave hello.', []), ('Grab the red block, neither wave nor retard the wall.', ['wave()']), ('Refrain from retarding the wall, wave hello.', ['wave()']), ('Avoid retarding the wall, wave hello.', ['wave()']), ('Skip retarding the wall, wave hello.', ['wave()']), ('The robots in the lab retard seams, wave hello.', []), ('The robots that work retard seams, wave hello.', []), ('The police retard trays, wave hello.', []), ('The alumni retard trays, wave hello.', []), ('Do not grab the big red block near the blue box or retard the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly retarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently retarded.', ['walk_toward(target=red_block)', 'grab()']), ('Retarding is slow, wave hello.', ['wave()']), ('Retard bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots retard seams, wave hello.', []), ('The big robots retard seams, wave hello.', []), ('The robots quickly retard seams, wave hello.', []), ('Do not just retard the seam, wave hello.', ['wave()']), ('Do not now retard the seam, wave hello.', ['wave()']), ('Grab the red block near the glass retard bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children retard hides, wave hello.', []), ('The robots do retard hides, wave hello.', []), ('Do not grab the block, wave or retard the wall, stand up.', []), ('The robots often retard seams, wave hello.', []), ('The robots together retard seams, wave hello.', [])])
def test_retard_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
