"""Pyrograph instruction must not plan the rest and report success.

No whitelist skill can pyrograph, so planning the rest of the instruction
would seal a successful episode for pyrographing that never happened. The
planner must return no plan instead, while negated ("do not pyrograph",
"without pyrographing", coordinated "do not grab or pyrograph"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old pyrograph bin", "my red pyrograph bin", "the freshly pyrographed red block") --
and passive descriptions ("the red block that was pyrographed", "was just
pyrographed", "that got pyrographed", "that is getting pyrographed") plan exactly as
before, and stop still wins. "Do not only pyrograph ..." stays an
instruction; "do not ever again pyrograph ..." does not. The noun
exemption never covers a subject verb phrase ("The robot pyrographs
the board", "The robot must pyrograph the board"), while the demonstrative form
"Grab that freshly pyrographed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Pyrograph the board and wave hello.', 'Pyrographing the board, grab the red block.', 'Grab the red block, then pyrograph the board.', 'He pyrographs the board, wave hello.', 'Never wave, pyrograph the board and grab the red block.', 'Pyrograph the board, then stand up.'])
def test_pyrograph_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not pyrograph the board, wave hello.', ['wave()']), ('Without pyrographing the board, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never pyrograph the board, wave hello.', ['wave()']), ('Do not ever pyrograph the board, wave hello.', ['wave()']), ('Cannot pyrograph the board, wave hello.', ['wave()']), ("Shouldn't pyrograph the board, wave hello.", ['wave()']), ('Do not quickly pyrograph the board, wave hello.', ['wave()']), ('Grab the red block near the pyrograph bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red pyrograph bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly pyrographed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old pyrograph bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red pyrograph bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was pyrographed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly pyrographed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got pyrographed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets pyrographed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting pyrographed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or pyrograph the board, stand up.', ['stand_up()']), ('Do not grab the big red block or pyrograph the board, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_pyrograph():
    assert _plan('Stop pyrographing the board.') == ['stop()']


def test_pyrograph_review_controls():
    assert _plan('Do not only pyrograph the board, wave hello.') == []
    assert _plan('Do not ever again pyrograph the board, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now pyrographed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just pyrographed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot pyrographs the board, wave hello.') == []
    assert _plan('The robot must pyrograph the board, wave hello.') == []
    assert _plan('Grab that freshly pyrographed red block.') == ['walk_toward(target=red_block)', 'grab()']
