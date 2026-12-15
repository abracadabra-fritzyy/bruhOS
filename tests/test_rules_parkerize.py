"""Parkerize instruction must not plan the rest and report success.

No whitelist skill can parkerize, so planning the rest of the instruction
would seal a successful episode for parkerizing that never happened. The
planner must return no plan instead, while negated ("do not parkerize",
"without parkerizing", coordinated "do not grab or parkerize"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old parkerize bin", "my red parkerize bin", "the freshly parkerized red block") --
and passive descriptions ("the red block that was parkerized", "was just
parkerized", "that got parkerized", "that is getting parkerized") plan exactly as
before, and stop still wins. "Do not only parkerize ..." stays an
instruction; "do not ever again parkerize ..." does not. The noun
exemption never covers a subject verb phrase ("The robot parkerizes
the steel", "The robot must parkerize the steel"), while the demonstrative form
"Grab that freshly parkerized red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Parkerize the steel and wave hello.', 'Parkerizing the steel, grab the red block.', 'Grab the red block, then parkerize the steel.', 'He parkerizes the steel, wave hello.', 'Never wave, parkerize the steel and grab the red block.', 'Parkerize the steel, then stand up.'])
def test_parkerize_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not parkerize the steel, wave hello.', ['wave()']), ('Without parkerizing the steel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never parkerize the steel, wave hello.', ['wave()']), ('Do not ever parkerize the steel, wave hello.', ['wave()']), ('Cannot parkerize the steel, wave hello.', ['wave()']), ("Shouldn't parkerize the steel, wave hello.", ['wave()']), ('Do not quickly parkerize the steel, wave hello.', ['wave()']), ('Grab the red block near the parkerize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red parkerize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly parkerized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old parkerize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red parkerize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was parkerized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly parkerized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got parkerized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets parkerized every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting parkerized.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or parkerize the steel, stand up.', ['stand_up()']), ('Do not grab the big red block or parkerize the steel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_parkerize():
    assert _plan('Stop parkerizing the steel.') == ['stop()']


def test_parkerize_review_controls():
    assert _plan('Do not only parkerize the steel, wave hello.') == []
    assert _plan('Do not ever again parkerize the steel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now parkerized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just parkerized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot parkerizes the steel, wave hello.') == []
    assert _plan('The robot must parkerize the steel, wave hello.') == []
    assert _plan('Grab that freshly parkerized red block.') == ['walk_toward(target=red_block)', 'grab()']
