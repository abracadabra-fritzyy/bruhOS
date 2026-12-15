"""Kerf instruction must not plan the rest and report success.

No whitelist skill can kerf, so planning the rest of the instruction
would seal a successful episode for kerfing that never happened. The
planner must return no plan instead, while negated ("do not kerf",
"without kerfing", coordinated "do not grab or kerf"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old kerf bin", "my red kerf bin", "the freshly kerfed red block") --
and passive descriptions ("the red block that was kerfed", "was just
kerfed", "that got kerfed", "that is getting kerfed") plan exactly as
before, and stop still wins. "Do not only kerf ..." stays an
instruction; "do not ever again kerf ..." does not. The noun
exemption never covers a subject verb phrase ("The robot kerfs
the board", "The robot must kerf the board"), while the demonstrative form
"Grab that freshly kerfed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Kerf the board and wave hello.', 'Kerfing the board, grab the red block.', 'Grab the red block, then kerf the board.', 'He kerfs the board, wave hello.', 'Never wave, kerf the board and grab the red block.', 'Kerf the board, then stand up.'])
def test_kerf_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not kerf the board, wave hello.', ['wave()']), ('Without kerfing the board, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never kerf the board, wave hello.', ['wave()']), ('Do not ever kerf the board, wave hello.', ['wave()']), ('Cannot kerf the board, wave hello.', ['wave()']), ("Shouldn't kerf the board, wave hello.", ['wave()']), ('Do not quickly kerf the board, wave hello.', ['wave()']), ('Grab the red block near the kerf bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red kerf bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly kerfed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old kerf bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red kerf bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was kerfed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly kerfed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got kerfed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets kerfed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting kerfed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or kerf the board, stand up.', ['stand_up()']), ('Do not grab the big red block or kerf the board, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_kerf():
    assert _plan('Stop kerfing the board.') == ['stop()']


def test_kerf_review_controls():
    assert _plan('Do not only kerf the board, wave hello.') == []
    assert _plan('Do not ever again kerf the board, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now kerfed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just kerfed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot kerfs the board, wave hello.') == []
    assert _plan('The robot must kerf the board, wave hello.') == []
    assert _plan('Grab that freshly kerfed red block.') == ['walk_toward(target=red_block)', 'grab()']
