"""Ceruse instruction must not plan the rest and report success.

No whitelist skill can ceruse, so planning the rest of the instruction
would seal a successful episode for cerusing that never happened. The
planner must return no plan instead, while negated ("do not ceruse",
"without cerusing", coordinated "do not grab or ceruse"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old ceruse bin", "my red ceruse bin", "the freshly cerused red block") --
and passive descriptions ("the red block that was cerused", "was just
cerused", "that got cerused", "that is getting cerused") plan exactly as
before, and stop still wins. "Do not only ceruse ..." stays an
instruction; "do not ever again ceruse ..." does not. The noun
exemption never covers a subject verb phrase ("The robot ceruses
the board", "The robot must ceruse the board"), while the demonstrative form
"Grab that freshly cerused red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Ceruse the board and wave hello.', 'Cerusing the board, grab the red block.', 'Grab the red block, then ceruse the board.', 'He ceruses the board, wave hello.', 'Never wave, ceruse the board and grab the red block.', 'Ceruse the board, then stand up.'])
def test_ceruse_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ceruse the board, wave hello.', ['wave()']), ('Without cerusing the board, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never ceruse the board, wave hello.', ['wave()']), ('Do not ever ceruse the board, wave hello.', ['wave()']), ('Cannot ceruse the board, wave hello.', ['wave()']), ("Shouldn't ceruse the board, wave hello.", ['wave()']), ('Do not quickly ceruse the board, wave hello.', ['wave()']), ('Grab the red block near the ceruse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red ceruse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly cerused red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old ceruse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red ceruse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was cerused.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly cerused.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got cerused.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets cerused every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting cerused.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or ceruse the board, stand up.', ['stand_up()']), ('Do not grab the big red block or ceruse the board, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_ceruse():
    assert _plan('Stop cerusing the board.') == ['stop()']


def test_ceruse_review_controls():
    assert _plan('Do not only ceruse the board, wave hello.') == []
    assert _plan('Do not ever again ceruse the board, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now cerused.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just cerused.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot ceruses the board, wave hello.') == []
    assert _plan('The robot must ceruse the board, wave hello.') == []
    assert _plan('Grab that freshly cerused red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ceruse the wall.', []), ('Do not merely ceruse the wall, wave hello.', []), ('Do not simply ceruse the wall, wave hello.', []), ('Do not solely ceruse the wall, wave hello.', []), ('Grab the red block, neither wave nor ceruse the wall.', ['wave()']), ('Refrain from cerusing the wall, wave hello.', ['wave()']), ('Avoid cerusing the wall, wave hello.', ['wave()']), ('Skip cerusing the wall, wave hello.', ['wave()']), ('The robots in the lab ceruse seams, wave hello.', []), ('The robots that work ceruse seams, wave hello.', []), ('The police ceruse trays, wave hello.', []), ('The alumni ceruse trays, wave hello.', []), ('Do not grab the big red block near the blue box or ceruse the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly cerused.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently cerused.', ['walk_toward(target=red_block)', 'grab()']), ('Cerusing is slow, wave hello.', ['wave()']), ('Ceruse bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots ceruse seams, wave hello.', []), ('The big robots ceruse seams, wave hello.', []), ('The robots quickly ceruse seams, wave hello.', []), ('Do not just ceruse the seam, wave hello.', ['wave()']), ('Do not now ceruse the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ceruse bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ceruse hides, wave hello.', []), ('The robots do ceruse hides, wave hello.', []), ('Do not grab the block, wave or ceruse the wall, stand up.', []), ('The robots often ceruse seams, wave hello.', []), ('The robots together ceruse seams, wave hello.', [])])
def test_ceruse_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
