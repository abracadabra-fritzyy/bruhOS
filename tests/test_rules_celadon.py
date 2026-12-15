"""Celadon instruction must not plan the rest and report success.

No whitelist skill can celadon, so planning the rest of the instruction
would seal a successful episode for celadoning that never happened. The
planner must return no plan instead, while negated ("do not celadon",
"without celadoning", coordinated "do not grab or celadon"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old celadon bin", "my red celadon bin", "the freshly celadoned red block") --
and passive descriptions ("the red block that was celadoned", "was just
celadoned", "that got celadoned", "that is getting celadoned") plan exactly as
before, and stop still wins. "Do not only celadon ..." stays an
instruction; "do not ever again celadon ..." does not. The noun
exemption never covers a subject verb phrase ("The robot celadons
the vase", "The robot must celadon the vase"), while the demonstrative form
"Grab that freshly celadoned red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Celadon the vase and wave hello.', 'Celadoning the vase, grab the red block.', 'Grab the red block, then celadon the vase.', 'He celadons the vase, wave hello.', 'Never wave, celadon the vase and grab the red block.', 'Celadon the vase, then stand up.'])
def test_celadon_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not celadon the vase, wave hello.', ['wave()']), ('Without celadoning the vase, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never celadon the vase, wave hello.', ['wave()']), ('Do not ever celadon the vase, wave hello.', ['wave()']), ('Cannot celadon the vase, wave hello.', ['wave()']), ("Shouldn't celadon the vase, wave hello.", ['wave()']), ('Do not quickly celadon the vase, wave hello.', ['wave()']), ('Grab the red block near the celadon bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red celadon bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly celadoned red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old celadon bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red celadon bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was celadoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly celadoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got celadoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets celadoned every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting celadoned.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or celadon the vase, stand up.', ['stand_up()']), ('Do not grab the big red block or celadon the vase, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_celadon():
    assert _plan('Stop celadoning the vase.') == ['stop()']


def test_celadon_review_controls():
    assert _plan('Do not only celadon the vase, wave hello.') == []
    assert _plan('Do not ever again celadon the vase, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now celadoned.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just celadoned.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot celadons the vase, wave hello.') == []
    assert _plan('The robot must celadon the vase, wave hello.') == []
    assert _plan('Grab that freshly celadoned red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or celadon the wall.', []), ('Do not merely celadon the wall, wave hello.', []), ('Do not simply celadon the wall, wave hello.', []), ('Do not solely celadon the wall, wave hello.', []), ('Grab the red block, neither wave nor celadon the wall.', ['wave()']), ('Refrain from celadoning the wall, wave hello.', ['wave()']), ('Avoid celadoning the wall, wave hello.', ['wave()']), ('Skip celadoning the wall, wave hello.', ['wave()']), ('The robots in the lab celadon seams, wave hello.', []), ('The robots that work celadon seams, wave hello.', []), ('The police celadon trays, wave hello.', []), ('The alumni celadon trays, wave hello.', []), ('Do not grab the big red block near the blue box or celadon the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly celadoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently celadoned.', ['walk_toward(target=red_block)', 'grab()']), ('Celadoning is slow, wave hello.', ['wave()']), ('Celadon bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots celadon seams, wave hello.', []), ('The big robots celadon seams, wave hello.', []), ('The robots quickly celadon seams, wave hello.', []), ('Do not just celadon the seam, wave hello.', ['wave()']), ('Do not now celadon the seam, wave hello.', ['wave()']), ('Grab the red block near the glass celadon bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children celadon hides, wave hello.', []), ('The robots do celadon hides, wave hello.', []), ('Do not grab the block, wave or celadon the wall, stand up.', []), ('The robots often celadon seams, wave hello.', []), ('The robots together celadon seams, wave hello.', []), ('Grab the red block near the celadons.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining celadoned, wave hello.', []), ('Do a celadon wave.', []), ('Do not grab and celadon the wall, wave hello.', ['wave()']), ('Do not under any circumstances celadon the wall, wave hello.', ['wave()']), ('Ce ladon the wall and wave hello.', []), ('Do not ce ladon the wall, wave hello.', ['wave()']), ('Grab the red block and use the celadon on it.', []), ('Grab the red block and apply the celadon to it.', []), ('Wave hello and pour the celadon on the block.', []), ('Grab the red block near the celadon on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Celadon is slow, wave hello.', ['wave()']), ('Celadon coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab celadon seams, wave hello.', []), ('The robots that work in the big lab celadon seams, wave hello.', []), ('Grab the red block celadoned yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block celadoned, wave hello.', []), ('Grab the red block that remains celadoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems celadoned.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or celadon the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or celadon the wall, stand up.', ['stand_up()']), ('No more celadoning, wave hello.', ['wave()']), ('Instead of celadoning, wave hello.', ['wave()']), ('Rather than celadon the wall, wave hello.', ['wave()']), ('Instead of waving, celadon the wall.', []), ('Celadon-free boards are red, wave hello.', ['wave()']), ('Celadoning the board is slow, wave hello.', ['wave()']), ('Celadoning seams takes time, wave hello.', ['wave()']), ('Celadoning the board, grab the red block.', []), ('Cel-adon the wall and wave hello.', []), ('Do a celadon.', []), ('Make a celadon.', []), ('Perform a celadon.', []), ('Give it a celadon.', []), ('Do a celadon on the seam, wave hello.', []), ('Do a quick celadon, wave hello.', []), ('Do not do a celadon, wave hello.', ['wave()']), ('Never give it a celadon, wave hello.', ['wave()']), ('Grab the celadon bin.', ['walk_toward(target=box)', 'grab()']), ('Make a celadon bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot celadon pots, wave hello.', []), ('The robot celadon cloth, wave hello.', []), ('The big robot celadon pots, wave hello.', []), ('It celadon pots, wave hello.', []), ('The red celadon pots are red, wave hello.', ['wave()']), ('The celadon pots are red, wave hello.', ['wave()']), ('The robot celadon bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or celadon the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or celadon the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or celadon the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or celadon the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, celadon the wall.', [])])
def test_celadon_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
