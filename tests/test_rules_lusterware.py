"""Lusterware instruction must not plan the rest and report success.

No whitelist skill can lusterware, so planning the rest of the instruction
would seal a successful episode for lusterwareing that never happened. The
planner must return no plan instead, while negated ("do not lusterware",
"without lusterwareing", coordinated "do not grab or lusterware"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old lusterware bin", "my red lusterware bin", "the freshly lusterwareed red block") --
and passive descriptions ("the red block that was lusterwareed", "was just
lusterwareed", "that got lusterwareed", "that is getting lusterwareed") plan exactly as
before, and stop still wins. "Do not only lusterware ..." stays an
instruction; "do not ever again lusterware ..." does not. The noun
exemption never covers a subject verb phrase ("The robot lusterwares
the bowl", "The robot must lusterware the bowl"), while the demonstrative form
"Grab that freshly lusterwareed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Lusterware the bowl and wave hello.', 'Lusterwareing the bowl, grab the red block.', 'Grab the red block, then lusterware the bowl.', 'He lusterwares the bowl, wave hello.', 'Never wave, lusterware the bowl and grab the red block.', 'Lusterware the bowl, then stand up.'])
def test_lusterware_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not lusterware the bowl, wave hello.', ['wave()']), ('Without lusterwareing the bowl, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never lusterware the bowl, wave hello.', ['wave()']), ('Do not ever lusterware the bowl, wave hello.', ['wave()']), ('Cannot lusterware the bowl, wave hello.', ['wave()']), ("Shouldn't lusterware the bowl, wave hello.", ['wave()']), ('Do not quickly lusterware the bowl, wave hello.', ['wave()']), ('Grab the red block near the lusterware bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red lusterware bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly lusterwareed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old lusterware bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red lusterware bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was lusterwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly lusterwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got lusterwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets lusterwareed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting lusterwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or lusterware the bowl, stand up.', ['stand_up()']), ('Do not grab the big red block or lusterware the bowl, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_lusterware():
    assert _plan('Stop lusterwareing the bowl.') == ['stop()']


def test_lusterware_review_controls():
    assert _plan('Do not only lusterware the bowl, wave hello.') == []
    assert _plan('Do not ever again lusterware the bowl, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now lusterwareed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just lusterwareed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot lusterwares the bowl, wave hello.') == []
    assert _plan('The robot must lusterware the bowl, wave hello.') == []
    assert _plan('Grab that freshly lusterwareed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or lusterware the wall.', []), ('Do not merely lusterware the wall, wave hello.', []), ('Do not simply lusterware the wall, wave hello.', []), ('Do not solely lusterware the wall, wave hello.', []), ('Grab the red block, neither wave nor lusterware the wall.', ['wave()']), ('Refrain from lusterwareing the wall, wave hello.', ['wave()']), ('Avoid lusterwareing the wall, wave hello.', ['wave()']), ('Skip lusterwareing the wall, wave hello.', ['wave()']), ('The robots in the lab lusterware seams, wave hello.', []), ('The robots that work lusterware seams, wave hello.', []), ('The police lusterware trays, wave hello.', []), ('The alumni lusterware trays, wave hello.', []), ('Do not grab the big red block near the blue box or lusterware the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly lusterwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently lusterwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Lusterwareing is slow, wave hello.', ['wave()']), ('Lusterware bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots lusterware seams, wave hello.', []), ('The big robots lusterware seams, wave hello.', []), ('The robots quickly lusterware seams, wave hello.', []), ('Do not just lusterware the seam, wave hello.', ['wave()']), ('Do not now lusterware the seam, wave hello.', ['wave()']), ('Grab the red block near the glass lusterware bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children lusterware hides, wave hello.', []), ('The robots do lusterware hides, wave hello.', []), ('Do not grab the block, wave or lusterware the wall, stand up.', []), ('The robots often lusterware seams, wave hello.', []), ('The robots together lusterware seams, wave hello.', []), ('Grab the red block near the lusterwares.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining lusterwareed, wave hello.', []), ('Do a lusterware wave.', []), ('Do not grab and lusterware the wall, wave hello.', ['wave()']), ('Do not under any circumstances lusterware the wall, wave hello.', ['wave()']), ('Lu sterware the wall and wave hello.', []), ('Do not lu sterware the wall, wave hello.', ['wave()']), ('Grab the red block and use the lusterware on it.', []), ('Grab the red block and apply the lusterware to it.', []), ('Wave hello and pour the lusterware on the block.', []), ('Grab the red block near the lusterware on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Lusterware is slow, wave hello.', ['wave()']), ('Lusterware coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab lusterware seams, wave hello.', []), ('The robots that work in the big lab lusterware seams, wave hello.', []), ('Grab the red block lusterwareed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block lusterwareed, wave hello.', []), ('Grab the red block that remains lusterwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems lusterwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or lusterware the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or lusterware the wall, stand up.', ['stand_up()']), ('No more lusterwareing, wave hello.', ['wave()']), ('Instead of lusterwareing, wave hello.', ['wave()']), ('Rather than lusterware the wall, wave hello.', ['wave()']), ('Instead of waving, lusterware the wall.', []), ('Lusterware-free boards are red, wave hello.', ['wave()']), ('Lusterwareing the board is slow, wave hello.', ['wave()']), ('Lusterwareing seams takes time, wave hello.', ['wave()']), ('Lusterwareing the board, grab the red block.', []), ('Lus-terware the wall and wave hello.', []), ('Do a lusterware.', []), ('Make a lusterware.', []), ('Perform a lusterware.', []), ('Give it a lusterware.', []), ('Do a lusterware on the seam, wave hello.', []), ('Do a quick lusterware, wave hello.', []), ('Do not do a lusterware, wave hello.', ['wave()']), ('Never give it a lusterware, wave hello.', ['wave()']), ('Grab the lusterware bin.', ['walk_toward(target=box)', 'grab()']), ('Make a lusterware bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot lusterware pots, wave hello.', []), ('The robot lusterware cloth, wave hello.', []), ('The big robot lusterware pots, wave hello.', []), ('It lusterware pots, wave hello.', []), ('The red lusterware pots are red, wave hello.', ['wave()']), ('The lusterware pots are red, wave hello.', ['wave()']), ('The robot lusterware bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or lusterware the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or lusterware the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or lusterware the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or lusterware the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, lusterware the wall.', [])])
def test_lusterware_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
