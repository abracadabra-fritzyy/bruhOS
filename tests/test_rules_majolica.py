"""Majolica instruction must not plan the rest and report success.

No whitelist skill can majolica, so planning the rest of the instruction
would seal a successful episode for majolicaing that never happened. The
planner must return no plan instead, while negated ("do not majolica",
"without majolicaing", coordinated "do not grab or majolica"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old majolica bin", "my red majolica bin", "the freshly majolicaed red block") --
and passive descriptions ("the red block that was majolicaed", "was just
majolicaed", "that got majolicaed", "that is getting majolicaed") plan exactly as
before, and stop still wins. "Do not only majolica ..." stays an
instruction; "do not ever again majolica ..." does not. The noun
exemption never covers a subject verb phrase ("The robot majolicas
the pot", "The robot must majolica the pot"), while the demonstrative form
"Grab that freshly majolicaed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Majolica the pot and wave hello.', 'Majolicaing the pot, grab the red block.', 'Grab the red block, then majolica the pot.', 'He majolicas the pot, wave hello.', 'Never wave, majolica the pot and grab the red block.', 'Majolica the pot, then stand up.'])
def test_majolica_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not majolica the pot, wave hello.', ['wave()']), ('Without majolicaing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never majolica the pot, wave hello.', ['wave()']), ('Do not ever majolica the pot, wave hello.', ['wave()']), ('Cannot majolica the pot, wave hello.', ['wave()']), ("Shouldn't majolica the pot, wave hello.", ['wave()']), ('Do not quickly majolica the pot, wave hello.', ['wave()']), ('Grab the red block near the majolica bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red majolica bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly majolicaed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old majolica bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red majolica bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was majolicaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly majolicaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got majolicaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets majolicaed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting majolicaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or majolica the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or majolica the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_majolica():
    assert _plan('Stop majolicaing the pot.') == ['stop()']


def test_majolica_review_controls():
    assert _plan('Do not only majolica the pot, wave hello.') == []
    assert _plan('Do not ever again majolica the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now majolicaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just majolicaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot majolicas the pot, wave hello.') == []
    assert _plan('The robot must majolica the pot, wave hello.') == []
    assert _plan('Grab that freshly majolicaed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or majolica the wall.', []), ('Do not merely majolica the wall, wave hello.', []), ('Do not simply majolica the wall, wave hello.', []), ('Do not solely majolica the wall, wave hello.', []), ('Grab the red block, neither wave nor majolica the wall.', ['wave()']), ('Refrain from majolicaing the wall, wave hello.', ['wave()']), ('Avoid majolicaing the wall, wave hello.', ['wave()']), ('Skip majolicaing the wall, wave hello.', ['wave()']), ('The robots in the lab majolica seams, wave hello.', []), ('The robots that work majolica seams, wave hello.', []), ('The police majolica trays, wave hello.', []), ('The alumni majolica trays, wave hello.', []), ('Do not grab the big red block near the blue box or majolica the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly majolicaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently majolicaed.', ['walk_toward(target=red_block)', 'grab()']), ('Majolicaing is slow, wave hello.', ['wave()']), ('Majolica bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots majolica seams, wave hello.', []), ('The big robots majolica seams, wave hello.', []), ('The robots quickly majolica seams, wave hello.', []), ('Do not just majolica the seam, wave hello.', ['wave()']), ('Do not now majolica the seam, wave hello.', ['wave()']), ('Grab the red block near the glass majolica bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children majolica hides, wave hello.', []), ('The robots do majolica hides, wave hello.', []), ('Do not grab the block, wave or majolica the wall, stand up.', []), ('The robots often majolica seams, wave hello.', []), ('The robots together majolica seams, wave hello.', [])])
def test_majolica_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
