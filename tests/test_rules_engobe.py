"""Engobe instruction must not plan the rest and report success.

No whitelist skill can engobe, so planning the rest of the instruction
would seal a successful episode for engobing that never happened. The
planner must return no plan instead, while negated ("do not engobe",
"without engobing", coordinated "do not grab or engobe"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old engobe bin", "my red engobe bin", "the freshly engobed red block") --
and passive descriptions ("the red block that was engobed", "was just
engobed", "that got engobed", "that is getting engobed") plan exactly as
before, and stop still wins. "Do not only engobe ..." stays an
instruction; "do not ever again engobe ..." does not. The noun
exemption never covers a subject verb phrase ("The robot engobes
the vase", "The robot must engobe the vase"), while the demonstrative form
"Grab that freshly engobed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Engobe the vase and wave hello.', 'Engobing the vase, grab the red block.', 'Grab the red block, then engobe the vase.', 'He engobes the vase, wave hello.', 'Never wave, engobe the vase and grab the red block.', 'Engobe the vase, then stand up.'])
def test_engobe_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not engobe the vase, wave hello.', ['wave()']), ('Without engobing the vase, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never engobe the vase, wave hello.', ['wave()']), ('Do not ever engobe the vase, wave hello.', ['wave()']), ('Cannot engobe the vase, wave hello.', ['wave()']), ("Shouldn't engobe the vase, wave hello.", ['wave()']), ('Do not quickly engobe the vase, wave hello.', ['wave()']), ('Grab the red block near the engobe bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red engobe bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly engobed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old engobe bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red engobe bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was engobed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly engobed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got engobed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets engobed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting engobed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or engobe the vase, stand up.', ['stand_up()']), ('Do not grab the big red block or engobe the vase, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_engobe():
    assert _plan('Stop engobing the vase.') == ['stop()']


def test_engobe_review_controls():
    assert _plan('Do not only engobe the vase, wave hello.') == []
    assert _plan('Do not ever again engobe the vase, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now engobed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just engobed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot engobes the vase, wave hello.') == []
    assert _plan('The robot must engobe the vase, wave hello.') == []
    assert _plan('Grab that freshly engobed red block.') == ['walk_toward(target=red_block)', 'grab()']
