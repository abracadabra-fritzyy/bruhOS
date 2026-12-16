"""Tilemaking instruction must not plan the rest and report success.

No whitelist skill can tilemaking, so planning the rest of the instruction
would seal a successful episode for tilemakinging that never happened. The
planner must return no plan instead, while negated ("do not tilemaking",
"without tilemakinging", coordinated "do not grab or tilemaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tilemaking bin", "my red tilemaking bin", "the freshly tilemakinged red block") --
and passive descriptions ("the red block that was tilemakinged", "was just
tilemakinged", "that got tilemakinged", "that is getting tilemakinged") plan exactly as
before, and stop still wins. "Do not only tilemaking ..." stays an
instruction; "do not ever again tilemaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tilemakings
the panel", "The robot must tilemaking the panel"), while the demonstrative form
"Grab that freshly tilemakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tilemaking the panel and wave hello.', 'Tilemakinging the panel, grab the red block.', 'Grab the red block, then tilemaking the panel.', 'He tilemakings the panel, wave hello.', 'Never wave, tilemaking the panel and grab the red block.', 'Tilemaking the panel, then stand up.'])
def test_tilemaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tilemaking the panel, wave hello.', ['wave()']), ('Without tilemakinging the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tilemaking the panel, wave hello.', ['wave()']), ('Do not ever tilemaking the panel, wave hello.', ['wave()']), ('Cannot tilemaking the panel, wave hello.', ['wave()']), ("Shouldn't tilemaking the panel, wave hello.", ['wave()']), ('Do not quickly tilemaking the panel, wave hello.', ['wave()']), ('Grab the red block near the tilemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tilemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly tilemakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tilemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tilemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was tilemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly tilemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got tilemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets tilemakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting tilemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tilemaking the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or tilemaking the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tilemaking():
    assert _plan('Stop tilemakinging the panel.') == ['stop()']


def test_tilemaking_review_controls():
    assert _plan('Do not only tilemaking the panel, wave hello.') == []
    assert _plan('Do not ever again tilemaking the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now tilemakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just tilemakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tilemakings the panel, wave hello.') == []
    assert _plan('The robot must tilemaking the panel, wave hello.') == []
    assert _plan('Grab that freshly tilemakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tilemaking the wall.', []), ('Do not merely tilemaking the wall, wave hello.', []), ('Do not simply tilemaking the wall, wave hello.', []), ('Do not solely tilemaking the wall, wave hello.', []), ('Grab the red block, neither wave nor tilemaking the wall.', ['wave()']), ('Refrain from tilemakinging the wall, wave hello.', ['wave()']), ('Avoid tilemakinging the wall, wave hello.', ['wave()']), ('Skip tilemakinging the wall, wave hello.', ['wave()']), ('The robots in the lab tilemaking seams, wave hello.', []), ('The robots that work tilemaking seams, wave hello.', []), ('The police tilemaking trays, wave hello.', []), ('The alumni tilemaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or tilemaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly tilemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently tilemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Tilemakinging is slow, wave hello.', ['wave()']), ('Tilemaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tilemaking seams, wave hello.', []), ('The big robots tilemaking seams, wave hello.', []), ('The robots quickly tilemaking seams, wave hello.', []), ('Do not just tilemaking the seam, wave hello.', ['wave()']), ('Do not now tilemaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tilemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tilemaking hides, wave hello.', []), ('The robots do tilemaking hides, wave hello.', []), ('Do not grab the block, wave or tilemaking the wall, stand up.', []), ('The robots often tilemaking seams, wave hello.', []), ('The robots together tilemaking seams, wave hello.', []), ('Grab the red block near the tilemakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining tilemakinged, wave hello.', []), ('Do a tilemaking wave.', []), ('Do not grab and tilemaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances tilemaking the wall, wave hello.', ['wave()']), ('Ti lemaking the wall and wave hello.', []), ('Do not ti lemaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the tilemaking on it.', []), ('Grab the red block and apply the tilemaking to it.', []), ('Wave hello and pour the tilemaking on the block.', []), ('Grab the red block near the tilemaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Tilemaking is slow, wave hello.', ['wave()']), ('Tilemaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab tilemaking seams, wave hello.', []), ('The robots that work in the big lab tilemaking seams, wave hello.', []), ('Grab the red block tilemakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block tilemakinged, wave hello.', []), ('Grab the red block that remains tilemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems tilemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or tilemaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or tilemaking the wall, stand up.', ['stand_up()']), ('No more tilemakinging, wave hello.', ['wave()']), ('Instead of tilemakinging, wave hello.', ['wave()']), ('Rather than tilemaking the wall, wave hello.', ['wave()']), ('Instead of waving, tilemaking the wall.', []), ('Tilemaking-free boards are red, wave hello.', ['wave()']), ('Tilemakinging the board is slow, wave hello.', ['wave()']), ('Tilemakinging seams takes time, wave hello.', ['wave()']), ('Tilemakinging the board, grab the red block.', []), ('Til-emaking the wall and wave hello.', []), ('Do a tilemaking.', []), ('Make a tilemaking.', []), ('Perform a tilemaking.', []), ('Give it a tilemaking.', []), ('Do a tilemaking on the seam, wave hello.', []), ('Do a quick tilemaking, wave hello.', []), ('Do not do a tilemaking, wave hello.', ['wave()']), ('Never give it a tilemaking, wave hello.', ['wave()']), ('Grab the tilemaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a tilemaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot tilemaking pots, wave hello.', []), ('The robot tilemaking cloth, wave hello.', []), ('The big robot tilemaking pots, wave hello.', []), ('It tilemaking pots, wave hello.', []), ('The red tilemaking pots are red, wave hello.', ['wave()']), ('The tilemaking pots are red, wave hello.', ['wave()']), ('The robot tilemaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or tilemaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or tilemaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or tilemaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or tilemaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, tilemaking the wall.', [])])
def test_tilemaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
