"""Dado instruction must not plan the rest and report success.

No whitelist skill can dado, so planning the rest of the instruction
would seal a successful episode for dadoing that never happened. The
planner must return no plan instead, while negated ("do not dado",
"without dadoing", coordinated "do not grab or dado"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old dado bin", "my red dado bin", "the freshly dadoed red block") --
and passive descriptions ("the red block that was dadoed", "was just
dadoed", "that got dadoed", "that is getting dadoed") plan exactly as
before, and stop still wins. "Do not only dado ..." stays an
instruction; "do not ever again dado ..." does not. The noun
exemption never covers a subject verb phrase ("The robot dadoes
the board", "The robot must dado the board"), while the demonstrative form
"Grab that freshly dadoed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Dado the board and wave hello.', 'Dadoing the board, grab the red block.', 'Grab the red block, then dado the board.', 'He dadoes the board, wave hello.', 'Never wave, dado the board and grab the red block.', 'Dado the board, then stand up.'])
def test_dado_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not dado the board, wave hello.', ['wave()']), ('Without dadoing the board, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never dado the board, wave hello.', ['wave()']), ('Do not ever dado the board, wave hello.', ['wave()']), ('Cannot dado the board, wave hello.', ['wave()']), ("Shouldn't dado the board, wave hello.", ['wave()']), ('Do not quickly dado the board, wave hello.', ['wave()']), ('Grab the red block near the dado bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red dado bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly dadoed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old dado bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red dado bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was dadoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly dadoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got dadoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets dadoed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting dadoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or dado the board, stand up.', ['stand_up()']), ('Do not grab the big red block or dado the board, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_dado():
    assert _plan('Stop dadoing the board.') == ['stop()']


def test_dado_review_controls():
    assert _plan('Do not only dado the board, wave hello.') == []
    assert _plan('Do not ever again dado the board, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now dadoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just dadoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot dadoes the board, wave hello.') == []
    assert _plan('The robot must dado the board, wave hello.') == []
    assert _plan('Grab that freshly dadoed red block.') == ['walk_toward(target=red_block)', 'grab()']
