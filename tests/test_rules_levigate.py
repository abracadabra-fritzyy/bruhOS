"""Levigate instruction must not plan the rest and report success.

No whitelist skill can levigate, so planning the rest of the instruction
would seal a successful episode for levigating that never happened. The
planner must return no plan instead, while negated ("do not levigate",
"without levigating", coordinated "do not grab or levigate"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old levigate bin", "my red levigate bin", "the freshly levigated red block") --
and passive descriptions ("the red block that was levigated", "was just
levigated", "that got levigated", "that is getting levigated") plan exactly as
before, and stop still wins. "Do not only levigate ..." stays an
instruction; "do not ever again levigate ..." does not. The noun
exemption never covers a subject verb phrase ("The robot levigates
the powder", "The robot must levigate the powder"), while the demonstrative form
"Grab that freshly levigated red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Levigate the powder and wave hello.', 'Levigating the powder, grab the red block.', 'Grab the red block, then levigate the powder.', 'He levigates the powder, wave hello.', 'Never wave, levigate the powder and grab the red block.', 'Levigate the powder, then stand up.'])
def test_levigate_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not levigate the powder, wave hello.', ['wave()']), ('Without levigating the powder, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never levigate the powder, wave hello.', ['wave()']), ('Do not ever levigate the powder, wave hello.', ['wave()']), ('Cannot levigate the powder, wave hello.', ['wave()']), ("Shouldn't levigate the powder, wave hello.", ['wave()']), ('Do not quickly levigate the powder, wave hello.', ['wave()']), ('Grab the red block near the levigate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red levigate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly levigated red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old levigate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red levigate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was levigated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly levigated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got levigated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets levigated every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting levigated.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or levigate the powder, stand up.', ['stand_up()']), ('Do not grab the big red block or levigate the powder, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_levigate():
    assert _plan('Stop levigating the powder.') == ['stop()']


def test_levigate_review_controls():
    assert _plan('Do not only levigate the powder, wave hello.') == []
    assert _plan('Do not ever again levigate the powder, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now levigated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just levigated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot levigates the powder, wave hello.') == []
    assert _plan('The robot must levigate the powder, wave hello.') == []
    assert _plan('Grab that freshly levigated red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or levigate the wall.', []), ('Do not merely levigate the wall, wave hello.', []), ('Do not simply levigate the wall, wave hello.', []), ('Do not solely levigate the wall, wave hello.', []), ('Do not grab or levigate the wall, wave hello.', ['wave()']), ('Do not grab the big red block or levigate the wall, wave hello.', ['wave()']), ('The robots levigate seams, wave hello.', []), ('The big robots levigate seams, wave hello.', []), ('The robots quickly levigate seams, wave hello.', []), ('Do not just levigate the seam, wave hello.', ['wave()']), ('Do not now levigate the seam, wave hello.', ['wave()']), ('Grab the red block near the glass levigate bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children levigate hides, wave hello.', []), ('The robots do levigate hides, wave hello.', []), ('Do not grab the block, wave or levigate the wall, stand up.', [])])
def test_levigate_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or levigate the wall.', []), ('Do not merely levigate the wall, wave hello.', []), ('Do not simply levigate the wall, wave hello.', []), ('Do not solely levigate the wall, wave hello.', []), ('Do not grab or levigate the wall, wave hello.', ['wave()']), ('Do not grab the big red block or levigate the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor levigate the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from levigating the wall, wave hello.', ['wave()']), ('Avoid levigating the wall, wave hello.', ['wave()']), ('Skip levigating the wall, wave hello.', ['wave()']), ('The robots levigate seams, wave hello.', []), ('The big robots levigate seams, wave hello.', []), ('The robots quickly levigate seams, wave hello.', []), ('Do not just levigate the seam, wave hello.', ['wave()']), ('Do not now levigate the seam, wave hello.', ['wave()']), ('Grab the red block near the glass levigate bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children levigate hides, wave hello.', []), ('The robots do levigate hides, wave hello.', []), ('Do not grab the block, wave or levigate the wall, stand up.', []), ('The robots often levigate seams, wave hello.', []), ('The robots together levigate seams, wave hello.', [])])
def test_levigate_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
