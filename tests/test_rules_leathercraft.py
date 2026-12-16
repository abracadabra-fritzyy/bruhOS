"""Leathercraft instruction must not plan the rest and report success.

No whitelist skill can leathercraft, so planning the rest of the instruction
would seal a successful episode for leathercrafting that never happened. The
planner must return no plan instead, while negated ("do not leathercraft",
"without leathercrafting", coordinated "do not grab or leathercraft"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old leathercraft bin", "my red leathercraft bin", "the freshly leathercrafted red block") --
and passive descriptions ("the red block that was leathercrafted", "was just
leathercrafted", "that got leathercrafted", "that is getting leathercrafted") plan exactly as
before, and stop still wins. "Do not only leathercraft ..." stays an
instruction; "do not ever again leathercraft ..." does not. The noun
exemption never covers a subject verb phrase ("The robot leathercrafts
the wallet", "The robot must leathercraft the wallet"), while the demonstrative form
"Grab that freshly leathercrafted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Leathercraft the wallet and wave hello.', 'Leathercrafting the wallet, grab the red block.', 'Grab the red block, then leathercraft the wallet.', 'He leathercrafts the wallet, wave hello.', 'Never wave, leathercraft the wallet and grab the red block.', 'Leathercraft the wallet, then stand up.'])
def test_leathercraft_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not leathercraft the wallet, wave hello.', ['wave()']), ('Without leathercrafting the wallet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never leathercraft the wallet, wave hello.', ['wave()']), ('Do not ever leathercraft the wallet, wave hello.', ['wave()']), ('Cannot leathercraft the wallet, wave hello.', ['wave()']), ("Shouldn't leathercraft the wallet, wave hello.", ['wave()']), ('Do not quickly leathercraft the wallet, wave hello.', ['wave()']), ('Grab the red block near the leathercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red leathercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly leathercrafted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old leathercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red leathercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was leathercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly leathercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got leathercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets leathercrafted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting leathercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or leathercraft the wallet, stand up.', ['stand_up()']), ('Do not grab the big red block or leathercraft the wallet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_leathercraft():
    assert _plan('Stop leathercrafting the wallet.') == ['stop()']


def test_leathercraft_review_controls():
    assert _plan('Do not only leathercraft the wallet, wave hello.') == []
    assert _plan('Do not ever again leathercraft the wallet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now leathercrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just leathercrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot leathercrafts the wallet, wave hello.') == []
    assert _plan('The robot must leathercraft the wallet, wave hello.') == []
    assert _plan('Grab that freshly leathercrafted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or leathercraft the wall.', []), ('Do not merely leathercraft the wall, wave hello.', []), ('Do not simply leathercraft the wall, wave hello.', []), ('Do not solely leathercraft the wall, wave hello.', []), ('Grab the red block, neither wave nor leathercraft the wall.', ['wave()']), ('Refrain from leathercrafting the wall, wave hello.', ['wave()']), ('Avoid leathercrafting the wall, wave hello.', ['wave()']), ('Skip leathercrafting the wall, wave hello.', ['wave()']), ('The robots in the lab leathercraft seams, wave hello.', []), ('The robots that work leathercraft seams, wave hello.', []), ('The police leathercraft trays, wave hello.', []), ('The alumni leathercraft trays, wave hello.', []), ('Do not grab the big red block near the blue box or leathercraft the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly leathercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently leathercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Leathercrafting is slow, wave hello.', ['wave()']), ('Leathercraft bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots leathercraft seams, wave hello.', []), ('The big robots leathercraft seams, wave hello.', []), ('The robots quickly leathercraft seams, wave hello.', []), ('Do not just leathercraft the seam, wave hello.', ['wave()']), ('Do not now leathercraft the seam, wave hello.', ['wave()']), ('Grab the red block near the glass leathercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children leathercraft hides, wave hello.', []), ('The robots do leathercraft hides, wave hello.', []), ('Do not grab the block, wave or leathercraft the wall, stand up.', []), ('The robots often leathercraft seams, wave hello.', []), ('The robots together leathercraft seams, wave hello.', []), ('Grab the red block near the leathercrafts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining leathercrafted, wave hello.', []), ('Do a leathercraft wave.', []), ('Do not grab and leathercraft the wall, wave hello.', ['wave()']), ('Do not under any circumstances leathercraft the wall, wave hello.', ['wave()']), ('Le athercraft the wall and wave hello.', []), ('Do not le athercraft the wall, wave hello.', ['wave()']), ('Grab the red block and use the leathercraft on it.', []), ('Grab the red block and apply the leathercraft to it.', []), ('Wave hello and pour the leathercraft on the block.', []), ('Grab the red block near the leathercraft on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Leathercraft is slow, wave hello.', ['wave()']), ('Leathercraft coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab leathercraft seams, wave hello.', []), ('The robots that work in the big lab leathercraft seams, wave hello.', []), ('Grab the red block leathercrafted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block leathercrafted, wave hello.', []), ('Grab the red block that remains leathercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems leathercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or leathercraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or leathercraft the wall, stand up.', ['stand_up()']), ('No more leathercrafting, wave hello.', ['wave()']), ('Instead of leathercrafting, wave hello.', ['wave()']), ('Rather than leathercraft the wall, wave hello.', ['wave()']), ('Instead of waving, leathercraft the wall.', []), ('Leathercraft-free boards are red, wave hello.', ['wave()']), ('Leathercrafting the board is slow, wave hello.', ['wave()']), ('Leathercrafting seams takes time, wave hello.', ['wave()']), ('Leathercrafting the board, grab the red block.', []), ('Lea-thercraft the wall and wave hello.', []), ('Do a leathercraft.', []), ('Make a leathercraft.', []), ('Perform a leathercraft.', []), ('Give it a leathercraft.', []), ('Do a leathercraft on the seam, wave hello.', []), ('Do a quick leathercraft, wave hello.', []), ('Do not do a leathercraft, wave hello.', ['wave()']), ('Never give it a leathercraft, wave hello.', ['wave()']), ('Grab the leathercraft bin.', ['walk_toward(target=box)', 'grab()']), ('Make a leathercraft bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot leathercraft pots, wave hello.', []), ('The robot leathercraft cloth, wave hello.', []), ('The big robot leathercraft pots, wave hello.', []), ('It leathercraft pots, wave hello.', []), ('The red leathercraft pots are red, wave hello.', ['wave()']), ('The leathercraft pots are red, wave hello.', ['wave()']), ('The robot leathercraft bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or leathercraft the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or leathercraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or leathercraft the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or leathercraft the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, leathercraft the wall.', [])])
def test_leathercraft_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
