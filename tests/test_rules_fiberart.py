"""Fiberart instruction must not plan the rest and report success.

No whitelist skill can fiberart, so planning the rest of the instruction
would seal a successful episode for fiberarting that never happened. The
planner must return no plan instead, while negated ("do not fiberart",
"without fiberarting", coordinated "do not grab or fiberart"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old fiberart bin", "my red fiberart bin", "the freshly fiberarted red block") --
and passive descriptions ("the red block that was fiberarted", "was just
fiberarted", "that got fiberarted", "that is getting fiberarted") plan exactly as
before, and stop still wins. "Do not only fiberart ..." stays an
instruction; "do not ever again fiberart ..." does not. The noun
exemption never covers a subject verb phrase ("The robot fiberarts
the tapestry", "The robot must fiberart the tapestry"), while the demonstrative form
"Grab that freshly fiberarted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Fiberart the tapestry and wave hello.', 'Fiberarting the tapestry, grab the red block.', 'Grab the red block, then fiberart the tapestry.', 'He fiberarts the tapestry, wave hello.', 'Never wave, fiberart the tapestry and grab the red block.', 'Fiberart the tapestry, then stand up.'])
def test_fiberart_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not fiberart the tapestry, wave hello.', ['wave()']), ('Without fiberarting the tapestry, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never fiberart the tapestry, wave hello.', ['wave()']), ('Do not ever fiberart the tapestry, wave hello.', ['wave()']), ('Cannot fiberart the tapestry, wave hello.', ['wave()']), ("Shouldn't fiberart the tapestry, wave hello.", ['wave()']), ('Do not quickly fiberart the tapestry, wave hello.', ['wave()']), ('Grab the red block near the fiberart bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red fiberart bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly fiberarted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old fiberart bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red fiberart bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was fiberarted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly fiberarted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got fiberarted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets fiberarted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting fiberarted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or fiberart the tapestry, stand up.', ['stand_up()']), ('Do not grab the big red block or fiberart the tapestry, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_fiberart():
    assert _plan('Stop fiberarting the tapestry.') == ['stop()']


def test_fiberart_review_controls():
    assert _plan('Do not only fiberart the tapestry, wave hello.') == []
    assert _plan('Do not ever again fiberart the tapestry, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now fiberarted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just fiberarted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot fiberarts the tapestry, wave hello.') == []
    assert _plan('The robot must fiberart the tapestry, wave hello.') == []
    assert _plan('Grab that freshly fiberarted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or fiberart the wall.', []), ('Do not merely fiberart the wall, wave hello.', []), ('Do not simply fiberart the wall, wave hello.', []), ('Do not solely fiberart the wall, wave hello.', []), ('Grab the red block, neither wave nor fiberart the wall.', ['wave()']), ('Refrain from fiberarting the wall, wave hello.', ['wave()']), ('Avoid fiberarting the wall, wave hello.', ['wave()']), ('Skip fiberarting the wall, wave hello.', ['wave()']), ('The robots in the lab fiberart seams, wave hello.', []), ('The robots that work fiberart seams, wave hello.', []), ('The police fiberart trays, wave hello.', []), ('The alumni fiberart trays, wave hello.', []), ('Do not grab the big red block near the blue box or fiberart the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly fiberarted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently fiberarted.', ['walk_toward(target=red_block)', 'grab()']), ('Fiberarting is slow, wave hello.', ['wave()']), ('Fiberart bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots fiberart seams, wave hello.', []), ('The big robots fiberart seams, wave hello.', []), ('The robots quickly fiberart seams, wave hello.', []), ('Do not just fiberart the seam, wave hello.', ['wave()']), ('Do not now fiberart the seam, wave hello.', ['wave()']), ('Grab the red block near the glass fiberart bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children fiberart hides, wave hello.', []), ('The robots do fiberart hides, wave hello.', []), ('Do not grab the block, wave or fiberart the wall, stand up.', []), ('The robots often fiberart seams, wave hello.', []), ('The robots together fiberart seams, wave hello.', []), ('Grab the red block near the fiberarts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining fiberarted, wave hello.', []), ('Do a fiberart wave.', []), ('Do not grab and fiberart the wall, wave hello.', ['wave()']), ('Do not under any circumstances fiberart the wall, wave hello.', ['wave()']), ('Fi berart the wall and wave hello.', []), ('Do not fi berart the wall, wave hello.', ['wave()']), ('Grab the red block and use the fiberart on it.', []), ('Grab the red block and apply the fiberart to it.', []), ('Wave hello and pour the fiberart on the block.', []), ('Grab the red block near the fiberart on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Fiberart is slow, wave hello.', ['wave()']), ('Fiberart coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab fiberart seams, wave hello.', []), ('The robots that work in the big lab fiberart seams, wave hello.', []), ('Grab the red block fiberarted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block fiberarted, wave hello.', []), ('Grab the red block that remains fiberarted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems fiberarted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or fiberart the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or fiberart the wall, stand up.', ['stand_up()']), ('No more fiberarting, wave hello.', ['wave()']), ('Instead of fiberarting, wave hello.', ['wave()']), ('Rather than fiberart the wall, wave hello.', ['wave()']), ('Instead of waving, fiberart the wall.', []), ('Fiberart-free boards are red, wave hello.', ['wave()']), ('Fiberarting the board is slow, wave hello.', ['wave()']), ('Fiberarting seams takes time, wave hello.', ['wave()']), ('Fiberarting the board, grab the red block.', []), ('Fib-erart the wall and wave hello.', []), ('Do a fiberart.', []), ('Make a fiberart.', []), ('Perform a fiberart.', []), ('Give it a fiberart.', []), ('Do a fiberart on the seam, wave hello.', []), ('Do a quick fiberart, wave hello.', []), ('Do not do a fiberart, wave hello.', ['wave()']), ('Never give it a fiberart, wave hello.', ['wave()']), ('Grab the fiberart bin.', ['walk_toward(target=box)', 'grab()']), ('Make a fiberart bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot fiberart pots, wave hello.', []), ('The robot fiberart cloth, wave hello.', []), ('The big robot fiberart pots, wave hello.', []), ('It fiberart pots, wave hello.', []), ('The red fiberart pots are red, wave hello.', ['wave()']), ('The fiberart pots are red, wave hello.', ['wave()']), ('The robot fiberart bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or fiberart the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or fiberart the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or fiberart the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or fiberart the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, fiberart the wall.', [])])
def test_fiberart_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
