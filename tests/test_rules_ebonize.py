"""Ebonize instruction must not plan the rest and report success.

No whitelist skill can ebonize, so planning the rest of the instruction
would seal a successful episode for ebonizing that never happened. The
planner must return no plan instead, while negated ("do not ebonize",
"without ebonizing", coordinated "do not grab or ebonize"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old ebonize bin", "my red ebonize bin", "the freshly ebonized red block") --
and passive descriptions ("the red block that was ebonized", "was just
ebonized", "that got ebonized", "that is getting ebonized") plan exactly as
before, and stop still wins. "Do not only ebonize ..." stays an
instruction; "do not ever again ebonize ..." does not. The noun
exemption never covers a subject verb phrase ("The robot ebonizes
the wood", "The robot must ebonize the wood"), while the demonstrative form
"Grab that freshly ebonized red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Ebonize the wood and wave hello.', 'Ebonizing the wood, grab the red block.', 'Grab the red block, then ebonize the wood.', 'He ebonizes the wood, wave hello.', 'Never wave, ebonize the wood and grab the red block.', 'Ebonize the wood, then stand up.'])
def test_ebonize_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ebonize the wood, wave hello.', ['wave()']), ('Without ebonizing the wood, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never ebonize the wood, wave hello.', ['wave()']), ('Do not ever ebonize the wood, wave hello.', ['wave()']), ('Cannot ebonize the wood, wave hello.', ['wave()']), ("Shouldn't ebonize the wood, wave hello.", ['wave()']), ('Do not quickly ebonize the wood, wave hello.', ['wave()']), ('Grab the red block near the ebonize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red ebonize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly ebonized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old ebonize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red ebonize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was ebonized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly ebonized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got ebonized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets ebonized every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting ebonized.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or ebonize the wood, stand up.', ['stand_up()']), ('Do not grab the big red block or ebonize the wood, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_ebonize():
    assert _plan('Stop ebonizing the wood.') == ['stop()']


def test_ebonize_review_controls():
    assert _plan('Do not only ebonize the wood, wave hello.') == []
    assert _plan('Do not ever again ebonize the wood, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now ebonized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just ebonized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot ebonizes the wood, wave hello.') == []
    assert _plan('The robot must ebonize the wood, wave hello.') == []
    assert _plan('Grab that freshly ebonized red block.') == ['walk_toward(target=red_block)', 'grab()']
