"""Grisaille instruction must not plan the rest and report success.

No whitelist skill can grisaille, so planning the rest of the instruction
would seal a successful episode for grisailleing that never happened. The
planner must return no plan instead, while negated ("do not grisaille",
"without grisailleing", coordinated "do not grab or grisaille"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old grisaille bin", "my red grisaille bin", "the freshly grisailleed red block") --
and passive descriptions ("the red block that was grisailleed", "was just
grisailleed", "that got grisailleed", "that is getting grisailleed") plan exactly as
before, and stop still wins. "Do not only grisaille ..." stays an
instruction; "do not ever again grisaille ..." does not. The noun
exemption never covers a subject verb phrase ("The robot grisailles
the panel", "The robot must grisaille the panel"), while the demonstrative form
"Grab that freshly grisailleed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Grisaille the panel and wave hello.', 'Grisailleing the panel, grab the red block.', 'Grab the red block, then grisaille the panel.', 'He grisailles the panel, wave hello.', 'Never wave, grisaille the panel and grab the red block.', 'Grisaille the panel, then stand up.'])
def test_grisaille_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grisaille the panel, wave hello.', ['wave()']), ('Without grisailleing the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never grisaille the panel, wave hello.', ['wave()']), ('Do not ever grisaille the panel, wave hello.', ['wave()']), ('Cannot grisaille the panel, wave hello.', ['wave()']), ("Shouldn't grisaille the panel, wave hello.", ['wave()']), ('Do not quickly grisaille the panel, wave hello.', ['wave()']), ('Grab the red block near the grisaille bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red grisaille bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly grisailleed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old grisaille bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red grisaille bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was grisailleed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly grisailleed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got grisailleed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets grisailleed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting grisailleed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or grisaille the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or grisaille the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_grisaille():
    assert _plan('Stop grisailleing the panel.') == ['stop()']


def test_grisaille_review_controls():
    assert _plan('Do not only grisaille the panel, wave hello.') == []
    assert _plan('Do not ever again grisaille the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now grisailleed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just grisailleed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot grisailles the panel, wave hello.') == []
    assert _plan('The robot must grisaille the panel, wave hello.') == []
    assert _plan('Grab that freshly grisailleed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or grisaille the wall.', []), ('Do not merely grisaille the wall, wave hello.', []), ('Do not simply grisaille the wall, wave hello.', []), ('Do not solely grisaille the wall, wave hello.', []), ('Grab the red block, neither wave nor grisaille the wall.', ['wave()']), ('Refrain from grisailleing the wall, wave hello.', ['wave()']), ('Avoid grisailleing the wall, wave hello.', ['wave()']), ('Skip grisailleing the wall, wave hello.', ['wave()']), ('The robots in the lab grisaille seams, wave hello.', []), ('The robots that work grisaille seams, wave hello.', []), ('The police grisaille trays, wave hello.', []), ('The alumni grisaille trays, wave hello.', []), ('Do not grab the big red block near the blue box or grisaille the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly grisailleed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently grisailleed.', ['walk_toward(target=red_block)', 'grab()']), ('Grisailleing is slow, wave hello.', ['wave()']), ('Grisaille bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots grisaille seams, wave hello.', []), ('The big robots grisaille seams, wave hello.', []), ('The robots quickly grisaille seams, wave hello.', []), ('Do not just grisaille the seam, wave hello.', ['wave()']), ('Do not now grisaille the seam, wave hello.', ['wave()']), ('Grab the red block near the glass grisaille bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children grisaille hides, wave hello.', []), ('The robots do grisaille hides, wave hello.', []), ('Do not grab the block, wave or grisaille the wall, stand up.', []), ('The robots often grisaille seams, wave hello.', []), ('The robots together grisaille seams, wave hello.', []), ('Grab the red block near the grisailles.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining grisailleed, wave hello.', []), ('Do a grisaille wave.', []), ('Do not grab and grisaille the wall, wave hello.', ['wave()']), ('Do not under any circumstances grisaille the wall, wave hello.', ['wave()']), ('Gr isaille the wall and wave hello.', []), ('Do not gr isaille the wall, wave hello.', ['wave()']), ('Grab the red block and use the grisaille on it.', []), ('Grab the red block and apply the grisaille to it.', []), ('Wave hello and pour the grisaille on the block.', []), ('Grab the red block near the grisaille on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Grisaille is slow, wave hello.', ['wave()']), ('Grisaille coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab grisaille seams, wave hello.', []), ('The robots that work in the big lab grisaille seams, wave hello.', []), ('Grab the red block grisailleed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block grisailleed, wave hello.', []), ('Grab the red block that remains grisailleed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems grisailleed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or grisaille the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or grisaille the wall, stand up.', ['stand_up()']), ('No more grisailleing, wave hello.', ['wave()']), ('Instead of grisailleing, wave hello.', ['wave()']), ('Rather than grisaille the wall, wave hello.', ['wave()']), ('Instead of waving, grisaille the wall.', []), ('Grisaille-free boards are red, wave hello.', ['wave()']), ('Grisailleing the board is slow, wave hello.', ['wave()']), ('Grisailleing seams takes time, wave hello.', ['wave()']), ('Grisailleing the board, grab the red block.', []), ('Gri-saille the wall and wave hello.', []), ('Do a grisaille.', []), ('Make a grisaille.', []), ('Perform a grisaille.', []), ('Give it a grisaille.', []), ('Do a grisaille on the seam, wave hello.', []), ('Do a quick grisaille, wave hello.', []), ('Do not do a grisaille, wave hello.', ['wave()']), ('Never give it a grisaille, wave hello.', ['wave()']), ('Grab the grisaille bin.', ['walk_toward(target=box)', 'grab()']), ('Make a grisaille bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot grisaille pots, wave hello.', []), ('The robot grisaille cloth, wave hello.', []), ('The big robot grisaille pots, wave hello.', []), ('It grisaille pots, wave hello.', []), ('The red grisaille pots are red, wave hello.', ['wave()']), ('The grisaille pots are red, wave hello.', ['wave()']), ('The robot grisaille bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or grisaille the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or grisaille the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or grisaille the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or grisaille the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, grisaille the wall.', [])])
def test_grisaille_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
