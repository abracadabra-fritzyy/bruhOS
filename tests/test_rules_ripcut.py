"""Ripcut instruction must not plan the rest and report success.

No whitelist skill can ripcut, so planning the rest of the instruction
would seal a successful episode for ripcutting that never happened. The
planner must return no plan instead, while negated ("do not ripcut",
"without ripcutting", coordinated "do not grab or ripcut"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old ripcut bin", "my red ripcut bin", "the freshly ripcut red block") --
and passive descriptions ("the red block that was ripcut", "was just
ripcut", "that got ripcut", "that is getting ripcut") plan exactly as
before, and stop still wins. "Do not only ripcut ..." stays an
instruction; "do not ever again ripcut ..." does not. The noun
exemption never covers a subject verb phrase ("The robot ripcuts
the board", "The robot must ripcut the board"), while the demonstrative form
"Grab that freshly ripcut red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Ripcut the board and wave hello.', 'Ripcutting the board, grab the red block.', 'Grab the red block, then ripcut the board.', 'He ripcuts the board, wave hello.', 'Never wave, ripcut the board and grab the red block.', 'Ripcut the board, then stand up.'])
def test_ripcut_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ripcut the board, wave hello.', ['wave()']), ('Without ripcutting the board, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never ripcut the board, wave hello.', ['wave()']), ('Do not ever ripcut the board, wave hello.', ['wave()']), ('Cannot ripcut the board, wave hello.', ['wave()']), ("Shouldn't ripcut the board, wave hello.", ['wave()']), ('Do not quickly ripcut the board, wave hello.', ['wave()']), ('Grab the red block near the ripcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red ripcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly ripcut red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old ripcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red ripcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets ripcut every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or ripcut the board, stand up.', ['stand_up()']), ('Do not grab the big red block or ripcut the board, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_ripcut():
    assert _plan('Stop ripcutting the board.') == ['stop()']


def test_ripcut_review_controls():
    assert _plan('Do not only ripcut the board, wave hello.') == []
    assert _plan('Do not ever again ripcut the board, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now ripcut.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just ripcut.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot ripcuts the board, wave hello.') == []
    assert _plan('The robot must ripcut the board, wave hello.') == []
    assert _plan('Grab that freshly ripcut red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ripcut the wall.', []), ('Do not merely ripcut the wall, wave hello.', []), ('Do not simply ripcut the wall, wave hello.', []), ('Do not solely ripcut the wall, wave hello.', []), ('Grab the red block, neither wave nor ripcut the wall.', ['wave()']), ('Refrain from ripcutting the wall, wave hello.', ['wave()']), ('Avoid ripcutting the wall, wave hello.', ['wave()']), ('Skip ripcutting the wall, wave hello.', ['wave()']), ('The robots in the lab ripcut seams, wave hello.', []), ('The robots that work ripcut seams, wave hello.', []), ('The police ripcut trays, wave hello.', []), ('The alumni ripcut trays, wave hello.', []), ('Do not grab the big red block near the blue box or ripcut the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Ripcutting is slow, wave hello.', ['wave()']), ('Ripcut bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots ripcut seams, wave hello.', []), ('The big robots ripcut seams, wave hello.', []), ('The robots quickly ripcut seams, wave hello.', []), ('Do not just ripcut the seam, wave hello.', ['wave()']), ('Do not now ripcut the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ripcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ripcut hides, wave hello.', []), ('The robots do ripcut hides, wave hello.', []), ('Do not grab the block, wave or ripcut the wall, stand up.', []), ('The robots often ripcut seams, wave hello.', []), ('The robots together ripcut seams, wave hello.', [])])
def test_ripcut_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ripcut the wall.', []), ('Do not merely ripcut the wall, wave hello.', []), ('Do not simply ripcut the wall, wave hello.', []), ('Do not solely ripcut the wall, wave hello.', []), ('Do not grab or ripcut the wall, wave hello.', ['wave()']), ('Do not grab the big red block or ripcut the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor ripcut the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from ripcutting the wall, wave hello.', ['wave()']), ('Avoid ripcutting the wall, wave hello.', ['wave()']), ('Skip ripcutting the wall, wave hello.', ['wave()']), ('The robots in the lab ripcut seams, wave hello.', []), ('The robots that work ripcut seams, wave hello.', []), ('The police ripcut trays, wave hello.', []), ('The alumni ripcut trays, wave hello.', []), ('Do not grab the big red block near the blue box or ripcut the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Ripcutting is slow, wave hello.', ['wave()']), ('Ripcut bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the ripcuts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining ripcut, wave hello.', []), ('Do a ripcut wave.', []), ('Do not grab and ripcut the wall, wave hello.', ['wave()']), ('Do not under any circumstances ripcut the wall, wave hello.', ['wave()']), ('Ri pcut the wall and wave hello.', []), ('Do not ri pcut the wall, wave hello.', ['wave()']), ('Grab the red block and use the ripcut on it.', []), ('Grab the red block and apply the ripcut to it.', []), ('Wave hello and pour the ripcut on the block.', []), ('Grab the red block near the ripcut on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Ripcut is slow, wave hello.', ['wave()']), ('Ripcut coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab ripcut seams, wave hello.', []), ('The robots that work in the big lab ripcut seams, wave hello.', []), ('Grab the red block ripcut yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block ripcut, wave hello.', []), ('Grab the red block that remains ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems ripcut.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or ripcut the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or ripcut the wall, stand up.', ['stand_up()']), ('No more ripcutting, wave hello.', ['wave()']), ('Instead of ripcutting, wave hello.', ['wave()']), ('Rather than ripcut the wall, wave hello.', ['wave()']), ('Instead of waving, ripcut the wall.', []), ('Ripcut-free boards are red, wave hello.', ['wave()']), ('Ripcutting the board is slow, wave hello.', ['wave()']), ('Ripcutting seams takes time, wave hello.', ['wave()']), ('Ripcutting the board, grab the red block.', []), ('Rip-cut the wall and wave hello.', []), ('Grab the red block ripcut yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block ripcut, wave hello.', []), ('The robots ripcut seams, wave hello.', []), ('The big robots ripcut seams, wave hello.', []), ('The robots quickly ripcut seams, wave hello.', []), ('Do not just ripcut the seam, wave hello.', ['wave()']), ('Do not now ripcut the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ripcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ripcut hides, wave hello.', []), ('The robots do ripcut hides, wave hello.', []), ('Do not grab the block, wave or ripcut the wall, stand up.', []), ('The robots often ripcut seams, wave hello.', []), ('The robots together ripcut seams, wave hello.', [])])
def test_ripcut_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
