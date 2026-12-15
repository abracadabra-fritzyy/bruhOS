"""Keg instruction must not plan the rest and report success.

No whitelist skill can keg, so planning the rest of the instruction
would seal a successful episode for kegging that never happened. The
planner must return no plan instead, while negated ("do not keg",
"without kegging", coordinated "do not grab or keg"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old keg bin", "my red keg bin", "the freshly kegged red block") --
and passive descriptions ("the red block that was kegged", "was just
kegged", "that got kegged", "that is getting kegged") plan exactly as
before, and stop still wins. "Do not only keg ..." stays an
instruction; "do not ever again keg ..." does not. The noun
exemption never covers a subject verb phrase ("The robot kegs
the beer", "The robot must keg the beer"), while the demonstrative form
"Grab that freshly kegged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Keg the beer and wave hello.', 'Kegging the beer, grab the red block.', 'Grab the red block, then keg the beer.', 'He kegs the beer, wave hello.', 'Never wave, keg the beer and grab the red block.', 'Keg the beer, then stand up.'])
def test_keg_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not keg the beer, wave hello.', ['wave()']), ('Without kegging the beer, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never keg the beer, wave hello.', ['wave()']), ('Do not ever keg the beer, wave hello.', ['wave()']), ('Cannot keg the beer, wave hello.', ['wave()']), ("Shouldn't keg the beer, wave hello.", ['wave()']), ('Do not quickly keg the beer, wave hello.', ['wave()']), ('Grab the red block near the keg bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red keg bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly kegged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old keg bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red keg bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was kegged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly kegged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got kegged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets kegged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting kegged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or keg the beer, stand up.', ['stand_up()']), ('Do not grab the big red block or keg the beer, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_keg():
    assert _plan('Stop kegging the beer.') == ['stop()']


def test_keg_review_controls():
    assert _plan('Do not only keg the beer, wave hello.') == []
    assert _plan('Do not ever again keg the beer, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now kegged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just kegged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot kegs the beer, wave hello.') == []
    assert _plan('The robot must keg the beer, wave hello.') == []
    assert _plan('Grab that freshly kegged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or keg the wall.', []), ('Do not merely keg the wall, wave hello.', []), ('Do not simply keg the wall, wave hello.', []), ('Do not solely keg the wall, wave hello.', []), ('Grab the red block, neither wave nor keg the wall.', ['wave()']), ('Refrain from kegging the wall, wave hello.', ['wave()']), ('Avoid kegging the wall, wave hello.', ['wave()']), ('Skip kegging the wall, wave hello.', ['wave()']), ('The robots in the lab keg seams, wave hello.', []), ('The robots that work keg seams, wave hello.', []), ('The police keg trays, wave hello.', []), ('The alumni keg trays, wave hello.', []), ('Do not grab the big red block near the blue box or keg the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly kegged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently kegged.', ['walk_toward(target=red_block)', 'grab()']), ('Kegging is slow, wave hello.', ['wave()']), ('Keg bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots keg seams, wave hello.', []), ('The big robots keg seams, wave hello.', []), ('The robots quickly keg seams, wave hello.', []), ('Do not just keg the seam, wave hello.', ['wave()']), ('Do not now keg the seam, wave hello.', ['wave()']), ('Grab the red block near the glass keg bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children keg hides, wave hello.', []), ('The robots do keg hides, wave hello.', []), ('Do not grab the block, wave or keg the wall, stand up.', []), ('The robots often keg seams, wave hello.', []), ('The robots together keg seams, wave hello.', [])])
def test_keg_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
