"""Skimcoat instruction must not plan the rest and report success.

No whitelist skill can skimcoat, so planning the rest of the instruction
would seal a successful episode for skimcoating that never happened. The
planner must return no plan instead, while negated ("do not skimcoat",
"without skimcoating", coordinated "do not grab or skimcoat"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old skimcoat bin", "my red skimcoat bin", "the freshly skimcoated red block") --
and passive descriptions ("the red block that was skimcoated", "was just
skimcoated", "that got skimcoated", "that is getting skimcoated") plan exactly as
before, and stop still wins. "Do not only skimcoat ..." stays an
instruction; "do not ever again skimcoat ..." does not. The noun
exemption never covers a subject verb phrase ("The robot skimcoats
the wall", "The robot must skimcoat the wall"), while the demonstrative form
"Grab that freshly skimcoated red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Skimcoat the wall and wave hello.', 'Skimcoating the wall, grab the red block.', 'Grab the red block, then skimcoat the wall.', 'He skimcoats the wall, wave hello.', 'Never wave, skimcoat the wall and grab the red block.', 'Skimcoat the wall, then stand up.'])
def test_skimcoat_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not skimcoat the wall, wave hello.', ['wave()']), ('Without skimcoating the wall, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never skimcoat the wall, wave hello.', ['wave()']), ('Do not ever skimcoat the wall, wave hello.', ['wave()']), ('Cannot skimcoat the wall, wave hello.', ['wave()']), ("Shouldn't skimcoat the wall, wave hello.", ['wave()']), ('Do not quickly skimcoat the wall, wave hello.', ['wave()']), ('Grab the red block near the skimcoat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red skimcoat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly skimcoated red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old skimcoat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red skimcoat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was skimcoated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly skimcoated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got skimcoated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets skimcoated every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting skimcoated.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or skimcoat the wall, stand up.', ['stand_up()']), ('Do not grab the big red block or skimcoat the wall, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_skimcoat():
    assert _plan('Stop skimcoating the wall.') == ['stop()']


def test_skimcoat_review_controls():
    assert _plan('Do not only skimcoat the wall, wave hello.') == []
    assert _plan('Do not ever again skimcoat the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now skimcoated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just skimcoated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot skimcoats the wall, wave hello.') == []
    assert _plan('The robot must skimcoat the wall, wave hello.') == []
    assert _plan('Grab that freshly skimcoated red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or skimcoat the wall.', []), ('Do not merely skimcoat the wall, wave hello.', []), ('Do not simply skimcoat the wall, wave hello.', []), ('Do not solely skimcoat the wall, wave hello.', []), ('Grab the red block, neither wave nor skimcoat the wall.', ['wave()']), ('Refrain from skimcoating the wall, wave hello.', ['wave()']), ('Avoid skimcoating the wall, wave hello.', ['wave()']), ('Skip skimcoating the wall, wave hello.', ['wave()']), ('The robots in the lab skimcoat seams, wave hello.', []), ('The robots that work skimcoat seams, wave hello.', []), ('The police skimcoat trays, wave hello.', []), ('The alumni skimcoat trays, wave hello.', []), ('Do not grab the big red block near the blue box or skimcoat the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly skimcoated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently skimcoated.', ['walk_toward(target=red_block)', 'grab()']), ('Skimcoating is slow, wave hello.', ['wave()']), ('Skimcoat bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots skimcoat seams, wave hello.', []), ('The big robots skimcoat seams, wave hello.', []), ('The robots quickly skimcoat seams, wave hello.', []), ('Do not just skimcoat the seam, wave hello.', ['wave()']), ('Do not now skimcoat the seam, wave hello.', ['wave()']), ('Grab the red block near the glass skimcoat bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children skimcoat hides, wave hello.', []), ('The robots do skimcoat hides, wave hello.', []), ('Do not grab the block, wave or skimcoat the wall, stand up.', []), ('The robots often skimcoat seams, wave hello.', []), ('The robots together skimcoat seams, wave hello.', [])])
def test_skimcoat_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
