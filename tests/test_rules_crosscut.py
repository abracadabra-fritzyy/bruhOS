"""Crosscut instruction must not plan the rest and report success.

No whitelist skill can crosscut, so planning the rest of the instruction
would seal a successful episode for crosscutting that never happened. The
planner must return no plan instead, while negated ("do not crosscut",
"without crosscutting", coordinated "do not grab or crosscut"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old crosscut bin", "my red crosscut bin", "the freshly crosscut red block") --
and passive descriptions ("the red block that was crosscut", "was just
crosscut", "that got crosscut", "that is getting crosscut") plan exactly as
before, and stop still wins. "Do not only crosscut ..." stays an
instruction; "do not ever again crosscut ..." does not. The noun
exemption never covers a subject verb phrase ("The robot crosscuts
the board", "The robot must crosscut the board"), while the demonstrative form
"Grab that freshly crosscut red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Crosscut the board and wave hello.', 'Crosscutting the board, grab the red block.', 'Grab the red block, then crosscut the board.', 'He crosscuts the board, wave hello.', 'Never wave, crosscut the board and grab the red block.', 'Crosscut the board, then stand up.'])
def test_crosscut_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not crosscut the board, wave hello.', ['wave()']), ('Without crosscutting the board, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never crosscut the board, wave hello.', ['wave()']), ('Do not ever crosscut the board, wave hello.', ['wave()']), ('Cannot crosscut the board, wave hello.', ['wave()']), ("Shouldn't crosscut the board, wave hello.", ['wave()']), ('Do not quickly crosscut the board, wave hello.', ['wave()']), ('Grab the red block near the crosscut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red crosscut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly crosscut red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old crosscut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red crosscut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was crosscut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly crosscut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got crosscut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets crosscut every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting crosscut.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or crosscut the board, stand up.', ['stand_up()']), ('Do not grab the big red block or crosscut the board, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_crosscut():
    assert _plan('Stop crosscutting the board.') == ['stop()']


def test_crosscut_review_controls():
    assert _plan('Do not only crosscut the board, wave hello.') == []
    assert _plan('Do not ever again crosscut the board, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now crosscut.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just crosscut.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot crosscuts the board, wave hello.') == []
    assert _plan('The robot must crosscut the board, wave hello.') == []
    assert _plan('Grab that freshly crosscut red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or crosscut the wall.', []), ('Do not merely crosscut the wall, wave hello.', []), ('Do not simply crosscut the wall, wave hello.', []), ('Do not solely crosscut the wall, wave hello.', []), ('Grab the red block, neither wave nor crosscut the wall.', ['wave()']), ('Refrain from crosscutting the wall, wave hello.', ['wave()']), ('Avoid crosscutting the wall, wave hello.', ['wave()']), ('Skip crosscutting the wall, wave hello.', ['wave()']), ('The robots in the lab crosscut seams, wave hello.', []), ('The robots that work crosscut seams, wave hello.', []), ('The police crosscut trays, wave hello.', []), ('The alumni crosscut trays, wave hello.', []), ('Do not grab the big red block near the blue box or crosscut the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly crosscut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently crosscut.', ['walk_toward(target=red_block)', 'grab()']), ('Crosscutting is slow, wave hello.', ['wave()']), ('Crosscut bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots crosscut seams, wave hello.', []), ('The big robots crosscut seams, wave hello.', []), ('The robots quickly crosscut seams, wave hello.', []), ('Do not just crosscut the seam, wave hello.', ['wave()']), ('Do not now crosscut the seam, wave hello.', ['wave()']), ('Grab the red block near the glass crosscut bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children crosscut hides, wave hello.', []), ('The robots do crosscut hides, wave hello.', []), ('Do not grab the block, wave or crosscut the wall, stand up.', []), ('The robots often crosscut seams, wave hello.', []), ('The robots together crosscut seams, wave hello.', [])])
def test_crosscut_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
