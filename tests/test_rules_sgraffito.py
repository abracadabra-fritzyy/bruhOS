"""Sgraffito instruction must not plan the rest and report success.

No whitelist skill can sgraffito, so planning the rest of the instruction
would seal a successful episode for sgraffitoing that never happened. The
planner must return no plan instead, while negated ("do not sgraffito",
"without sgraffitoing", coordinated "do not grab or sgraffito"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old sgraffito bin", "my red sgraffito bin", "the freshly sgraffitoed red block") --
and passive descriptions ("the red block that was sgraffitoed", "was just
sgraffitoed", "that got sgraffitoed", "that is getting sgraffitoed") plan exactly as
before, and stop still wins. "Do not only sgraffito ..." stays an
instruction; "do not ever again sgraffito ..." does not. The noun
exemption never covers a subject verb phrase ("The robot sgraffitos
the pot", "The robot must sgraffito the pot"), while the demonstrative form
"Grab that freshly sgraffitoed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Sgraffito the pot and wave hello.', 'Sgraffitoing the pot, grab the red block.', 'Grab the red block, then sgraffito the pot.', 'He sgraffitos the pot, wave hello.', 'Never wave, sgraffito the pot and grab the red block.', 'Sgraffito the pot, then stand up.'])
def test_sgraffito_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not sgraffito the pot, wave hello.', ['wave()']), ('Without sgraffitoing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never sgraffito the pot, wave hello.', ['wave()']), ('Do not ever sgraffito the pot, wave hello.', ['wave()']), ('Cannot sgraffito the pot, wave hello.', ['wave()']), ("Shouldn't sgraffito the pot, wave hello.", ['wave()']), ('Do not quickly sgraffito the pot, wave hello.', ['wave()']), ('Grab the red block near the sgraffito bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red sgraffito bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly sgraffitoed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old sgraffito bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red sgraffito bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was sgraffitoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly sgraffitoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got sgraffitoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets sgraffitoed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting sgraffitoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or sgraffito the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or sgraffito the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_sgraffito():
    assert _plan('Stop sgraffitoing the pot.') == ['stop()']


def test_sgraffito_review_controls():
    assert _plan('Do not only sgraffito the pot, wave hello.') == []
    assert _plan('Do not ever again sgraffito the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now sgraffitoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just sgraffitoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot sgraffitos the pot, wave hello.') == []
    assert _plan('The robot must sgraffito the pot, wave hello.') == []
    assert _plan('Grab that freshly sgraffitoed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or sgraffito the wall.', []), ('Do not merely sgraffito the wall, wave hello.', []), ('Do not simply sgraffito the wall, wave hello.', []), ('Do not solely sgraffito the wall, wave hello.', []), ('Grab the red block, neither wave nor sgraffito the wall.', ['wave()']), ('Refrain from sgraffitoing the wall, wave hello.', ['wave()']), ('Avoid sgraffitoing the wall, wave hello.', ['wave()']), ('Skip sgraffitoing the wall, wave hello.', ['wave()']), ('The robots in the lab sgraffito seams, wave hello.', []), ('The robots that work sgraffito seams, wave hello.', []), ('The police sgraffito trays, wave hello.', []), ('The alumni sgraffito trays, wave hello.', []), ('Do not grab the big red block near the blue box or sgraffito the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly sgraffitoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently sgraffitoed.', ['walk_toward(target=red_block)', 'grab()']), ('Sgraffitoing is slow, wave hello.', ['wave()']), ('Sgraffito bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots sgraffito seams, wave hello.', []), ('The big robots sgraffito seams, wave hello.', []), ('The robots quickly sgraffito seams, wave hello.', []), ('Do not just sgraffito the seam, wave hello.', ['wave()']), ('Do not now sgraffito the seam, wave hello.', ['wave()']), ('Grab the red block near the glass sgraffito bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children sgraffito hides, wave hello.', []), ('The robots do sgraffito hides, wave hello.', []), ('Do not grab the block, wave or sgraffito the wall, stand up.', []), ('The robots often sgraffito seams, wave hello.', []), ('The robots together sgraffito seams, wave hello.', []), ('Grab the red block near the sgraffitos.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining sgraffitoed, wave hello.', []), ('Do a sgraffito wave.', []), ('Do not grab and sgraffito the wall, wave hello.', ['wave()']), ('Do not under any circumstances sgraffito the wall, wave hello.', ['wave()']), ('Sg raffito the wall and wave hello.', []), ('Do not sg raffito the wall, wave hello.', ['wave()']), ('Grab the red block and use the sgraffito on it.', []), ('Grab the red block and apply the sgraffito to it.', []), ('Wave hello and pour the sgraffito on the block.', []), ('Grab the red block near the sgraffito on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Sgraffito is slow, wave hello.', ['wave()']), ('Sgraffito coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab sgraffito seams, wave hello.', []), ('The robots that work in the big lab sgraffito seams, wave hello.', []), ('Grab the red block sgraffitoed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block sgraffitoed, wave hello.', []), ('Grab the red block that remains sgraffitoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems sgraffitoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or sgraffito the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or sgraffito the wall, stand up.', ['stand_up()']), ('No more sgraffitoing, wave hello.', ['wave()']), ('Instead of sgraffitoing, wave hello.', ['wave()']), ('Rather than sgraffito the wall, wave hello.', ['wave()']), ('Instead of waving, sgraffito the wall.', []), ('Sgraffito-free boards are red, wave hello.', ['wave()']), ('Sgraffitoing the board is slow, wave hello.', ['wave()']), ('Sgraffitoing seams takes time, wave hello.', ['wave()']), ('Sgraffitoing the board, grab the red block.', []), ('Sgr-affito the wall and wave hello.', []), ('Do a sgraffito.', []), ('Make a sgraffito.', []), ('Perform a sgraffito.', []), ('Give it a sgraffito.', []), ('Do a sgraffito on the seam, wave hello.', []), ('Do a quick sgraffito, wave hello.', []), ('Do not do a sgraffito, wave hello.', ['wave()']), ('Never give it a sgraffito, wave hello.', ['wave()']), ('Grab the sgraffito bin.', ['walk_toward(target=box)', 'grab()']), ('Make a sgraffito bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot sgraffito pots, wave hello.', []), ('The robot sgraffito cloth, wave hello.', []), ('The big robot sgraffito pots, wave hello.', []), ('It sgraffito pots, wave hello.', []), ('The red sgraffito pots are red, wave hello.', ['wave()']), ('The sgraffito pots are red, wave hello.', ['wave()']), ('The robot sgraffito bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or sgraffito the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or sgraffito the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or sgraffito the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or sgraffito the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, sgraffito the wall.', [])])
def test_sgraffito_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
