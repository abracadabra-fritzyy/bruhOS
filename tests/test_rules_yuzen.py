"""Yuzen instruction must not plan the rest and report success.

No whitelist skill can yuzen, so planning the rest of the instruction
would seal a successful episode for yuzening that never happened. The
planner must return no plan instead, while negated ("do not yuzen",
"without yuzening", coordinated "do not grab or yuzen"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old yuzen bin", "my red yuzen bin", "the freshly yuzened red block") --
and passive descriptions ("the red block that was yuzened", "was just
yuzened", "that got yuzened", "that is getting yuzened") plan exactly as
before, and stop still wins. "Do not only yuzen ..." stays an
instruction; "do not ever again yuzen ..." does not. The noun
exemption never covers a subject verb phrase ("The robot yuzens
the cloth", "The robot must yuzen the cloth"), while the demonstrative form
"Grab that freshly yuzened red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Yuzen the cloth and wave hello.', 'Yuzening the cloth, grab the red block.', 'Grab the red block, then yuzen the cloth.', 'He yuzens the cloth, wave hello.', 'Never wave, yuzen the cloth and grab the red block.', 'Yuzen the cloth, then stand up.'])
def test_yuzen_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not yuzen the cloth, wave hello.', ['wave()']), ('Without yuzening the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never yuzen the cloth, wave hello.', ['wave()']), ('Do not ever yuzen the cloth, wave hello.', ['wave()']), ('Cannot yuzen the cloth, wave hello.', ['wave()']), ("Shouldn't yuzen the cloth, wave hello.", ['wave()']), ('Do not quickly yuzen the cloth, wave hello.', ['wave()']), ('Grab the red block near the yuzen bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red yuzen bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly yuzened red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old yuzen bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red yuzen bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was yuzened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly yuzened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got yuzened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets yuzened every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting yuzened.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or yuzen the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or yuzen the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_yuzen():
    assert _plan('Stop yuzening the cloth.') == ['stop()']


def test_yuzen_review_controls():
    assert _plan('Do not only yuzen the cloth, wave hello.') == []
    assert _plan('Do not ever again yuzen the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now yuzened.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just yuzened.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot yuzens the cloth, wave hello.') == []
    assert _plan('The robot must yuzen the cloth, wave hello.') == []
    assert _plan('Grab that freshly yuzened red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or yuzen the wall.', []), ('Do not merely yuzen the wall, wave hello.', []), ('Do not simply yuzen the wall, wave hello.', []), ('Do not solely yuzen the wall, wave hello.', []), ('Grab the red block, neither wave nor yuzen the wall.', ['wave()']), ('Refrain from yuzening the wall, wave hello.', ['wave()']), ('Avoid yuzening the wall, wave hello.', ['wave()']), ('Skip yuzening the wall, wave hello.', ['wave()']), ('The robots in the lab yuzen seams, wave hello.', []), ('The robots that work yuzen seams, wave hello.', []), ('The police yuzen trays, wave hello.', []), ('The alumni yuzen trays, wave hello.', []), ('Do not grab the big red block near the blue box or yuzen the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly yuzened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently yuzened.', ['walk_toward(target=red_block)', 'grab()']), ('Yuzening is slow, wave hello.', ['wave()']), ('Yuzen bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots yuzen seams, wave hello.', []), ('The big robots yuzen seams, wave hello.', []), ('The robots quickly yuzen seams, wave hello.', []), ('Do not just yuzen the seam, wave hello.', ['wave()']), ('Do not now yuzen the seam, wave hello.', ['wave()']), ('Grab the red block near the glass yuzen bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children yuzen hides, wave hello.', []), ('The robots do yuzen hides, wave hello.', []), ('Do not grab the block, wave or yuzen the wall, stand up.', []), ('The robots often yuzen seams, wave hello.', []), ('The robots together yuzen seams, wave hello.', []), ('Grab the red block near the yuzens.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining yuzened, wave hello.', []), ('Do a yuzen wave.', []), ('Do not grab and yuzen the wall, wave hello.', ['wave()']), ('Do not under any circumstances yuzen the wall, wave hello.', ['wave()']), ('Yu zen the wall and wave hello.', []), ('Do not yu zen the wall, wave hello.', ['wave()']), ('Grab the red block and use the yuzen on it.', []), ('Grab the red block and apply the yuzen to it.', []), ('Wave hello and pour the yuzen on the block.', []), ('Grab the red block near the yuzen on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Yuzen is slow, wave hello.', ['wave()']), ('Yuzen coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab yuzen seams, wave hello.', []), ('The robots that work in the big lab yuzen seams, wave hello.', []), ('Grab the red block yuzened yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block yuzened, wave hello.', []), ('Grab the red block that remains yuzened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems yuzened.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or yuzen the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or yuzen the wall, stand up.', ['stand_up()']), ('No more yuzening, wave hello.', ['wave()']), ('Instead of yuzening, wave hello.', ['wave()']), ('Rather than yuzen the wall, wave hello.', ['wave()']), ('Instead of waving, yuzen the wall.', []), ('Yuzen-free boards are red, wave hello.', ['wave()']), ('Yuzening the board is slow, wave hello.', ['wave()']), ('Yuzening seams takes time, wave hello.', ['wave()']), ('Yuzening the board, grab the red block.', []), ('Yuz-en the wall and wave hello.', []), ('Do a yuzen.', []), ('Make a yuzen.', []), ('Perform a yuzen.', []), ('Give it a yuzen.', []), ('Do a yuzen on the seam, wave hello.', []), ('Do a quick yuzen, wave hello.', []), ('Do not do a yuzen, wave hello.', ['wave()']), ('Never give it a yuzen, wave hello.', ['wave()']), ('Grab the yuzen bin.', ['walk_toward(target=box)', 'grab()']), ('Make a yuzen bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot yuzen pots, wave hello.', []), ('The robot yuzen cloth, wave hello.', []), ('The big robot yuzen pots, wave hello.', []), ('It yuzen pots, wave hello.', []), ('The red yuzen pots are red, wave hello.', ['wave()']), ('The yuzen pots are red, wave hello.', ['wave()']), ('The robot yuzen bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or yuzen the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or yuzen the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or yuzen the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or yuzen the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, yuzen the wall.', [])])
def test_yuzen_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
