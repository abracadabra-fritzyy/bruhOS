"""Tsutsugaki instruction must not plan the rest and report success.

No whitelist skill can tsutsugaki, so planning the rest of the instruction
would seal a successful episode for tsutsugakiing that never happened. The
planner must return no plan instead, while negated ("do not tsutsugaki",
"without tsutsugakiing", coordinated "do not grab or tsutsugaki"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tsutsugaki bin", "my red tsutsugaki bin", "the freshly tsutsugakied red block") --
and passive descriptions ("the red block that was tsutsugakied", "was just
tsutsugakied", "that got tsutsugakied", "that is getting tsutsugakied") plan exactly as
before, and stop still wins. "Do not only tsutsugaki ..." stays an
instruction; "do not ever again tsutsugaki ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tsutsugakis
the cloth", "The robot must tsutsugaki the cloth"), while the demonstrative form
"Grab that freshly tsutsugakied red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tsutsugaki the cloth and wave hello.', 'Tsutsugakiing the cloth, grab the red block.', 'Grab the red block, then tsutsugaki the cloth.', 'He tsutsugakis the cloth, wave hello.', 'Never wave, tsutsugaki the cloth and grab the red block.', 'Tsutsugaki the cloth, then stand up.'])
def test_tsutsugaki_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tsutsugaki the cloth, wave hello.', ['wave()']), ('Without tsutsugakiing the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tsutsugaki the cloth, wave hello.', ['wave()']), ('Do not ever tsutsugaki the cloth, wave hello.', ['wave()']), ('Cannot tsutsugaki the cloth, wave hello.', ['wave()']), ("Shouldn't tsutsugaki the cloth, wave hello.", ['wave()']), ('Do not quickly tsutsugaki the cloth, wave hello.', ['wave()']), ('Grab the red block near the tsutsugaki bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tsutsugaki bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly tsutsugakied red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tsutsugaki bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tsutsugaki bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was tsutsugakied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly tsutsugakied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got tsutsugakied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets tsutsugakied every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting tsutsugakied.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tsutsugaki the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or tsutsugaki the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tsutsugaki():
    assert _plan('Stop tsutsugakiing the cloth.') == ['stop()']


def test_tsutsugaki_review_controls():
    assert _plan('Do not only tsutsugaki the cloth, wave hello.') == []
    assert _plan('Do not ever again tsutsugaki the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now tsutsugakied.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just tsutsugakied.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tsutsugakis the cloth, wave hello.') == []
    assert _plan('The robot must tsutsugaki the cloth, wave hello.') == []
    assert _plan('Grab that freshly tsutsugakied red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tsutsugaki the wall.', []), ('Do not merely tsutsugaki the wall, wave hello.', []), ('Do not simply tsutsugaki the wall, wave hello.', []), ('Do not solely tsutsugaki the wall, wave hello.', []), ('Grab the red block, neither wave nor tsutsugaki the wall.', ['wave()']), ('Refrain from tsutsugakiing the wall, wave hello.', ['wave()']), ('Avoid tsutsugakiing the wall, wave hello.', ['wave()']), ('Skip tsutsugakiing the wall, wave hello.', ['wave()']), ('The robots in the lab tsutsugaki seams, wave hello.', []), ('The robots that work tsutsugaki seams, wave hello.', []), ('The police tsutsugaki trays, wave hello.', []), ('The alumni tsutsugaki trays, wave hello.', []), ('Do not grab the big red block near the blue box or tsutsugaki the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly tsutsugakied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently tsutsugakied.', ['walk_toward(target=red_block)', 'grab()']), ('Tsutsugakiing is slow, wave hello.', ['wave()']), ('Tsutsugaki bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tsutsugaki seams, wave hello.', []), ('The big robots tsutsugaki seams, wave hello.', []), ('The robots quickly tsutsugaki seams, wave hello.', []), ('Do not just tsutsugaki the seam, wave hello.', ['wave()']), ('Do not now tsutsugaki the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tsutsugaki bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tsutsugaki hides, wave hello.', []), ('The robots do tsutsugaki hides, wave hello.', []), ('Do not grab the block, wave or tsutsugaki the wall, stand up.', []), ('The robots often tsutsugaki seams, wave hello.', []), ('The robots together tsutsugaki seams, wave hello.', []), ('Grab the red block near the tsutsugakis.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining tsutsugakied, wave hello.', []), ('Do a tsutsugaki wave.', []), ('Do not grab and tsutsugaki the wall, wave hello.', ['wave()']), ('Do not under any circumstances tsutsugaki the wall, wave hello.', ['wave()']), ('Ts utsugaki the wall and wave hello.', []), ('Do not ts utsugaki the wall, wave hello.', ['wave()']), ('Grab the red block and use the tsutsugaki on it.', []), ('Grab the red block and apply the tsutsugaki to it.', []), ('Wave hello and pour the tsutsugaki on the block.', []), ('Grab the red block near the tsutsugaki on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Tsutsugaki is slow, wave hello.', ['wave()']), ('Tsutsugaki coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab tsutsugaki seams, wave hello.', []), ('The robots that work in the big lab tsutsugaki seams, wave hello.', []), ('Grab the red block tsutsugakied yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block tsutsugakied, wave hello.', []), ('Grab the red block that remains tsutsugakied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems tsutsugakied.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or tsutsugaki the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or tsutsugaki the wall, stand up.', ['stand_up()']), ('No more tsutsugakiing, wave hello.', ['wave()']), ('Instead of tsutsugakiing, wave hello.', ['wave()']), ('Rather than tsutsugaki the wall, wave hello.', ['wave()']), ('Instead of waving, tsutsugaki the wall.', []), ('Tsutsugaki-free boards are red, wave hello.', ['wave()']), ('Tsutsugakiing the board is slow, wave hello.', ['wave()']), ('Tsutsugakiing seams takes time, wave hello.', ['wave()']), ('Tsutsugakiing the board, grab the red block.', []), ('Tsu-tsugaki the wall and wave hello.', []), ('Do a tsutsugaki.', []), ('Make a tsutsugaki.', []), ('Perform a tsutsugaki.', []), ('Give it a tsutsugaki.', []), ('Do a tsutsugaki on the seam, wave hello.', []), ('Do a quick tsutsugaki, wave hello.', []), ('Do not do a tsutsugaki, wave hello.', ['wave()']), ('Never give it a tsutsugaki, wave hello.', ['wave()']), ('Grab the tsutsugaki bin.', ['walk_toward(target=box)', 'grab()']), ('Make a tsutsugaki bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot tsutsugaki pots, wave hello.', []), ('The robot tsutsugaki cloth, wave hello.', []), ('The big robot tsutsugaki pots, wave hello.', []), ('It tsutsugaki pots, wave hello.', []), ('The red tsutsugaki pots are red, wave hello.', ['wave()']), ('The tsutsugaki pots are red, wave hello.', ['wave()']), ('The robot tsutsugaki bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or tsutsugaki the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or tsutsugaki the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or tsutsugaki the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or tsutsugaki the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, tsutsugaki the wall.', [])])
def test_tsutsugaki_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
