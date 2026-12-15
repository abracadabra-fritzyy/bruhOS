"""Boronize instruction must not plan the rest and report success.

No whitelist skill can boronize, so planning the rest of the instruction
would seal a successful episode for boronizing that never happened. The
planner must return no plan instead, while negated ("do not boronize",
"without boronizing", coordinated "do not grab or boronize"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old boronize bin", "my red boronize bin", "the freshly boronized red block") --
and passive descriptions ("the red block that was boronized", "was just
boronized", "that got boronized", "that is getting boronized") plan exactly as
before, and stop still wins. "Do not only boronize ..." stays an
instruction; "do not ever again boronize ..." does not. The noun
exemption never covers a subject verb phrase ("The robot boronizes
the steel", "The robot must boronize the steel"), while the demonstrative form
"Grab that freshly boronized red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Boronize the steel and wave hello.', 'Boronizing the steel, grab the red block.', 'Grab the red block, then boronize the steel.', 'He boronizes the steel, wave hello.', 'Never wave, boronize the steel and grab the red block.', 'Boronize the steel, then stand up.'])
def test_boronize_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not boronize the steel, wave hello.', ['wave()']), ('Without boronizing the steel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never boronize the steel, wave hello.', ['wave()']), ('Do not ever boronize the steel, wave hello.', ['wave()']), ('Cannot boronize the steel, wave hello.', ['wave()']), ("Shouldn't boronize the steel, wave hello.", ['wave()']), ('Do not quickly boronize the steel, wave hello.', ['wave()']), ('Grab the red block near the boronize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red boronize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly boronized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old boronize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red boronize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was boronized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly boronized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got boronized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets boronized every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting boronized.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or boronize the steel, stand up.', ['stand_up()']), ('Do not grab the big red block or boronize the steel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_boronize():
    assert _plan('Stop boronizing the steel.') == ['stop()']


def test_boronize_review_controls():
    assert _plan('Do not only boronize the steel, wave hello.') == []
    assert _plan('Do not ever again boronize the steel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now boronized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just boronized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot boronizes the steel, wave hello.') == []
    assert _plan('The robot must boronize the steel, wave hello.') == []
    assert _plan('Grab that freshly boronized red block.') == ['walk_toward(target=red_block)', 'grab()']
