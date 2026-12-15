"""Darn instruction must not plan the rest and report success.

No whitelist skill can darn, so planning the rest of the instruction
would seal a successful episode for darning that never happened. The
planner must return no plan instead, while negated ("do not darn",
"without darning", coordinated "do not grab or darn"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
darn bin", "my red darn bin", "the freshly darned red block") --
and passive descriptions ("the red block that was darned", "was freshly
darned") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Darn the socks and wave hello.', 'Darning the socks, grab the red block.', 'Grab the red block, then darn the socks.', 'He darns the socks, wave hello.', 'Never wave, darn the socks and grab the red block.', 'Darn the socks, then stand up.'])
def test_darn_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not darn the socks, wave hello.', ['wave()']), ('Without darning the socks, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never darn the socks, wave hello.', ['wave()']), ('Do not ever darn the socks, wave hello.', ['wave()']), ('Cannot darn the socks, wave hello.', ['wave()']), ("Shouldn't darn the socks, wave hello.", ['wave()']), ('Do not quickly darn the socks, wave hello.', ['wave()']), ('Grab the red block near the darn bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red darn bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly darned red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new darn bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red darn bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was darned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly darned.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or darn the socks, stand up.', ['stand_up()']), ('Do not grab the big red block or darn the socks, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_darn():
    assert _plan('Stop darning the socks.') == ['stop()']

def test_darn_review_controls():
    assert _plan('Do not only darn the wall, wave hello.') == []
    assert _plan('Do not ever again darn the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright darn bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now darned.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just darned.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got darned.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Darn it, wave hello.') == ['wave()']
    assert _plan('Darn the sock and wave hello.') == []
