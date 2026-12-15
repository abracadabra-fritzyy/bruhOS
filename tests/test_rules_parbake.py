"""Parbake instruction must not plan the rest and report success.

No whitelist skill can parbake, so planning the rest of the instruction
would seal a successful episode for parbaking that never happened. The
planner must return no plan instead, while negated ("do not parbake",
"without parbaking", coordinated "do not grab or parbake"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old parbake bin", "my red parbake bin", "the freshly parbaked red block") --
and passive descriptions ("the red block that was parbaked", "was just
parbaked", "that got parbaked", "that is getting parbaked") plan exactly as
before, and stop still wins. "Do not only parbake ..." stays an
instruction; "do not ever again parbake ..." does not. The noun
exemption never covers a subject verb phrase ("The robot parbakes
the crust", "The robot must parbake the crust"), while the demonstrative form
"Grab that freshly parbaked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Parbake the crust and wave hello.', 'Parbaking the crust, grab the red block.', 'Grab the red block, then parbake the crust.', 'He parbakes the crust, wave hello.', 'Never wave, parbake the crust and grab the red block.', 'Parbake the crust, then stand up.'])
def test_parbake_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not parbake the crust, wave hello.', ['wave()']), ('Without parbaking the crust, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never parbake the crust, wave hello.', ['wave()']), ('Do not ever parbake the crust, wave hello.', ['wave()']), ('Cannot parbake the crust, wave hello.', ['wave()']), ("Shouldn't parbake the crust, wave hello.", ['wave()']), ('Do not quickly parbake the crust, wave hello.', ['wave()']), ('Grab the red block near the parbake bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red parbake bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly parbaked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old parbake bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red parbake bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was parbaked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly parbaked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got parbaked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets parbaked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting parbaked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or parbake the crust, stand up.', ['stand_up()']), ('Do not grab the big red block or parbake the crust, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_parbake():
    assert _plan('Stop parbaking the crust.') == ['stop()']


def test_parbake_review_controls():
    assert _plan('Do not only parbake the crust, wave hello.') == []
    assert _plan('Do not ever again parbake the crust, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now parbaked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just parbaked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot parbakes the crust, wave hello.') == []
    assert _plan('The robot must parbake the crust, wave hello.') == []
    assert _plan('Grab that freshly parbaked red block.') == ['walk_toward(target=red_block)', 'grab()']
