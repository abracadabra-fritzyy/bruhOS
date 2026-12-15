"""Candlemaking instruction must not plan the rest and report success.

No whitelist skill can candlemaking, so planning the rest of the instruction
would seal a successful episode for candlemakinging that never happened. The
planner must return no plan instead, while negated ("do not candlemaking",
"without candlemakinging", coordinated "do not grab or candlemaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old candlemaking bin", "my red candlemaking bin", "the freshly candlemakinged red block") --
and passive descriptions ("the red block that was candlemakinged", "was just
candlemakinged", "that got candlemakinged", "that is getting candlemakinged") plan exactly as
before, and stop still wins. "Do not only candlemaking ..." stays an
instruction; "do not ever again candlemaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot candlemakings
the candle", "The robot must candlemaking the candle"), while the demonstrative form
"Grab that freshly candlemakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Candlemaking the candle and wave hello.', 'Candlemakinging the candle, grab the red block.', 'Grab the red block, then candlemaking the candle.', 'He candlemakings the candle, wave hello.', 'Never wave, candlemaking the candle and grab the red block.', 'Candlemaking the candle, then stand up.'])
def test_candlemaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not candlemaking the candle, wave hello.', ['wave()']), ('Without candlemakinging the candle, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never candlemaking the candle, wave hello.', ['wave()']), ('Do not ever candlemaking the candle, wave hello.', ['wave()']), ('Cannot candlemaking the candle, wave hello.', ['wave()']), ("Shouldn't candlemaking the candle, wave hello.", ['wave()']), ('Do not quickly candlemaking the candle, wave hello.', ['wave()']), ('Grab the red block near the candlemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red candlemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly candlemakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old candlemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red candlemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was candlemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly candlemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got candlemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets candlemakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting candlemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or candlemaking the candle, stand up.', ['stand_up()']), ('Do not grab the big red block or candlemaking the candle, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_candlemaking():
    assert _plan('Stop candlemakinging the candle.') == ['stop()']


def test_candlemaking_review_controls():
    assert _plan('Do not only candlemaking the candle, wave hello.') == []
    assert _plan('Do not ever again candlemaking the candle, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now candlemakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just candlemakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot candlemakings the candle, wave hello.') == []
    assert _plan('The robot must candlemaking the candle, wave hello.') == []
    assert _plan('Grab that freshly candlemakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or candlemaking the wall.', []), ('Do not merely candlemaking the wall, wave hello.', []), ('Do not simply candlemaking the wall, wave hello.', []), ('Do not solely candlemaking the wall, wave hello.', []), ('Grab the red block, neither wave nor candlemaking the wall.', ['wave()']), ('Refrain from candlemakinging the wall, wave hello.', ['wave()']), ('Avoid candlemakinging the wall, wave hello.', ['wave()']), ('Skip candlemakinging the wall, wave hello.', ['wave()']), ('The robots in the lab candlemaking seams, wave hello.', []), ('The robots that work candlemaking seams, wave hello.', []), ('The police candlemaking trays, wave hello.', []), ('The alumni candlemaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or candlemaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly candlemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently candlemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Candlemakinging is slow, wave hello.', ['wave()']), ('Candlemaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots candlemaking seams, wave hello.', []), ('The big robots candlemaking seams, wave hello.', []), ('The robots quickly candlemaking seams, wave hello.', []), ('Do not just candlemaking the seam, wave hello.', ['wave()']), ('Do not now candlemaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass candlemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children candlemaking hides, wave hello.', []), ('The robots do candlemaking hides, wave hello.', []), ('Do not grab the block, wave or candlemaking the wall, stand up.', []), ('The robots often candlemaking seams, wave hello.', []), ('The robots together candlemaking seams, wave hello.', []), ('Grab the red block near the candlemakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining candlemakinged, wave hello.', []), ('Do a candlemaking wave.', []), ('Do not grab and candlemaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances candlemaking the wall, wave hello.', ['wave()']), ('Ca ndlemaking the wall and wave hello.', []), ('Do not ca ndlemaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the candlemaking on it.', []), ('Grab the red block and apply the candlemaking to it.', []), ('Wave hello and pour the candlemaking on the block.', []), ('Grab the red block near the candlemaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Candlemaking is slow, wave hello.', ['wave()']), ('Candlemaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab candlemaking seams, wave hello.', []), ('The robots that work in the big lab candlemaking seams, wave hello.', []), ('Grab the red block candlemakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block candlemakinged, wave hello.', []), ('Grab the red block that remains candlemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems candlemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or candlemaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or candlemaking the wall, stand up.', ['stand_up()']), ('No more candlemakinging, wave hello.', ['wave()']), ('Instead of candlemakinging, wave hello.', ['wave()']), ('Rather than candlemaking the wall, wave hello.', ['wave()']), ('Instead of waving, candlemaking the wall.', []), ('Candlemaking-free boards are red, wave hello.', ['wave()']), ('Candlemakinging the board is slow, wave hello.', ['wave()']), ('Candlemakinging seams takes time, wave hello.', ['wave()']), ('Candlemakinging the board, grab the red block.', []), ('Can-dlemaking the wall and wave hello.', []), ('Do a candlemaking.', []), ('Make a candlemaking.', []), ('Perform a candlemaking.', []), ('Give it a candlemaking.', []), ('Do a candlemaking on the seam, wave hello.', []), ('Do a quick candlemaking, wave hello.', []), ('Do not do a candlemaking, wave hello.', ['wave()']), ('Never give it a candlemaking, wave hello.', ['wave()']), ('Grab the candlemaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a candlemaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot candlemaking pots, wave hello.', []), ('The robot candlemaking cloth, wave hello.', []), ('The big robot candlemaking pots, wave hello.', []), ('It candlemaking pots, wave hello.', []), ('The red candlemaking pots are red, wave hello.', ['wave()']), ('The candlemaking pots are red, wave hello.', ['wave()']), ('The robot candlemaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or candlemaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or candlemaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or candlemaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or candlemaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, candlemaking the wall.', [])])
def test_candlemaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
