"""Slake instruction must not plan the rest and report success.

No whitelist skill can slake, so planning the rest of the instruction
would seal a successful episode for slaking that never happened. The
planner must return no plan instead, while negated ("do not slake",
"without slaking", coordinated "do not grab or slake"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old slake bin", "my red slake bin", "the freshly slaked red block") --
and passive descriptions ("the red block that was slaked", "was just
slaked", "that got slaked", "that is getting slaked") plan exactly as
before, and stop still wins. "Do not only slake ..." stays an
instruction; "do not ever again slake ..." does not. The noun
exemption never covers a subject verb phrase ("The robot slakes
the lime", "The robot must slake the lime"), while the demonstrative form
"Grab that freshly slaked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Slake the lime and wave hello.', 'Slaking the lime, grab the red block.', 'Grab the red block, then slake the lime.', 'He slakes the lime, wave hello.', 'Never wave, slake the lime and grab the red block.', 'Slake the lime, then stand up.'])
def test_slake_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not slake the lime, wave hello.', ['wave()']), ('Without slaking the lime, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never slake the lime, wave hello.', ['wave()']), ('Do not ever slake the lime, wave hello.', ['wave()']), ('Cannot slake the lime, wave hello.', ['wave()']), ("Shouldn't slake the lime, wave hello.", ['wave()']), ('Do not quickly slake the lime, wave hello.', ['wave()']), ('Grab the red block near the slake bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red slake bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly slaked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old slake bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red slake bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was slaked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly slaked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got slaked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets slaked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting slaked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or slake the lime, stand up.', ['stand_up()']), ('Do not grab the big red block or slake the lime, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_slake():
    assert _plan('Stop slaking the lime.') == ['stop()']


def test_slake_review_controls():
    assert _plan('Do not only slake the lime, wave hello.') == []
    assert _plan('Do not ever again slake the lime, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now slaked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just slaked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot slakes the lime, wave hello.') == []
    assert _plan('The robot must slake the lime, wave hello.') == []
    assert _plan('Grab that freshly slaked red block.') == ['walk_toward(target=red_block)', 'grab()']
