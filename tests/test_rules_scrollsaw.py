"""Scrollsaw instruction must not plan the rest and report success.

No whitelist skill can scrollsaw, so planning the rest of the instruction
would seal a successful episode for scrollsawing that never happened. The
planner must return no plan instead, while negated ("do not scrollsaw",
"without scrollsawing", coordinated "do not grab or scrollsaw"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old scrollsaw bin", "my red scrollsaw bin", "the freshly scrollsawed red block") --
and passive descriptions ("the red block that was scrollsawed", "was just
scrollsawed", "that got scrollsawed", "that is getting scrollsawed") plan exactly as
before, and stop still wins. "Do not only scrollsaw ..." stays an
instruction; "do not ever again scrollsaw ..." does not. The noun
exemption never covers a subject verb phrase ("The robot scrollsaws
the board", "The robot must scrollsaw the board"), while the demonstrative form
"Grab that freshly scrollsawed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Scrollsaw the board and wave hello.', 'Scrollsawing the board, grab the red block.', 'Grab the red block, then scrollsaw the board.', 'He scrollsaws the board, wave hello.', 'Never wave, scrollsaw the board and grab the red block.', 'Scrollsaw the board, then stand up.'])
def test_scrollsaw_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not scrollsaw the board, wave hello.', ['wave()']), ('Without scrollsawing the board, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never scrollsaw the board, wave hello.', ['wave()']), ('Do not ever scrollsaw the board, wave hello.', ['wave()']), ('Cannot scrollsaw the board, wave hello.', ['wave()']), ("Shouldn't scrollsaw the board, wave hello.", ['wave()']), ('Do not quickly scrollsaw the board, wave hello.', ['wave()']), ('Grab the red block near the scrollsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red scrollsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly scrollsawed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old scrollsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red scrollsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was scrollsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly scrollsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got scrollsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets scrollsawed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting scrollsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or scrollsaw the board, stand up.', ['stand_up()']), ('Do not grab the big red block or scrollsaw the board, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_scrollsaw():
    assert _plan('Stop scrollsawing the board.') == ['stop()']


def test_scrollsaw_review_controls():
    assert _plan('Do not only scrollsaw the board, wave hello.') == []
    assert _plan('Do not ever again scrollsaw the board, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now scrollsawed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just scrollsawed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot scrollsaws the board, wave hello.') == []
    assert _plan('The robot must scrollsaw the board, wave hello.') == []
    assert _plan('Grab that freshly scrollsawed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or scrollsaw the wall.', []), ('Do not merely scrollsaw the wall, wave hello.', []), ('Do not simply scrollsaw the wall, wave hello.', []), ('Do not solely scrollsaw the wall, wave hello.', []), ('Grab the red block, neither wave nor scrollsaw the wall.', ['wave()']), ('Refrain from scrollsawing the wall, wave hello.', ['wave()']), ('Avoid scrollsawing the wall, wave hello.', ['wave()']), ('Skip scrollsawing the wall, wave hello.', ['wave()']), ('The robots in the lab scrollsaw seams, wave hello.', []), ('The robots that work scrollsaw seams, wave hello.', []), ('The police scrollsaw trays, wave hello.', []), ('The alumni scrollsaw trays, wave hello.', []), ('Do not grab the big red block near the blue box or scrollsaw the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly scrollsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently scrollsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Scrollsawing is slow, wave hello.', ['wave()']), ('Scrollsaw bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots scrollsaw seams, wave hello.', []), ('The big robots scrollsaw seams, wave hello.', []), ('The robots quickly scrollsaw seams, wave hello.', []), ('Do not just scrollsaw the seam, wave hello.', ['wave()']), ('Do not now scrollsaw the seam, wave hello.', ['wave()']), ('Grab the red block near the glass scrollsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children scrollsaw hides, wave hello.', []), ('The robots do scrollsaw hides, wave hello.', []), ('Do not grab the block, wave or scrollsaw the wall, stand up.', []), ('The robots often scrollsaw seams, wave hello.', []), ('The robots together scrollsaw seams, wave hello.', [])])
def test_scrollsaw_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
