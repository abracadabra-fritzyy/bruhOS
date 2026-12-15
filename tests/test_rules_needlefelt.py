"""Needlefelt instruction must not plan the rest and report success.

No whitelist skill can needlefelt, so planning the rest of the instruction
would seal a successful episode for needlefelting that never happened. The
planner must return no plan instead, while negated ("do not needlefelt",
"without needlefelting", coordinated "do not grab or needlefelt"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old needlefelt bin", "my red needlefelt bin", "the freshly needlefelted red block") --
and passive descriptions ("the red block that was needlefelted", "was just
needlefelted", "that got needlefelted", "that is getting needlefelted") plan exactly as
before, and stop still wins. "Do not only needlefelt ..." stays an
instruction; "do not ever again needlefelt ..." does not. The noun
exemption never covers a subject verb phrase ("The robot needlefelts
the wool", "The robot must needlefelt the wool"), while the demonstrative form
"Grab that freshly needlefelted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Needlefelt the wool and wave hello.', 'Needlefelting the wool, grab the red block.', 'Grab the red block, then needlefelt the wool.', 'He needlefelts the wool, wave hello.', 'Never wave, needlefelt the wool and grab the red block.', 'Needlefelt the wool, then stand up.'])
def test_needlefelt_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not needlefelt the wool, wave hello.', ['wave()']), ('Without needlefelting the wool, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never needlefelt the wool, wave hello.', ['wave()']), ('Do not ever needlefelt the wool, wave hello.', ['wave()']), ('Cannot needlefelt the wool, wave hello.', ['wave()']), ("Shouldn't needlefelt the wool, wave hello.", ['wave()']), ('Do not quickly needlefelt the wool, wave hello.', ['wave()']), ('Grab the red block near the needlefelt bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red needlefelt bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly needlefelted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old needlefelt bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red needlefelt bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was needlefelted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly needlefelted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got needlefelted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets needlefelted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting needlefelted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or needlefelt the wool, stand up.', ['stand_up()']), ('Do not grab the big red block or needlefelt the wool, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_needlefelt():
    assert _plan('Stop needlefelting the wool.') == ['stop()']


def test_needlefelt_review_controls():
    assert _plan('Do not only needlefelt the wool, wave hello.') == []
    assert _plan('Do not ever again needlefelt the wool, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now needlefelted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just needlefelted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot needlefelts the wool, wave hello.') == []
    assert _plan('The robot must needlefelt the wool, wave hello.') == []
    assert _plan('Grab that freshly needlefelted red block.') == ['walk_toward(target=red_block)', 'grab()']
