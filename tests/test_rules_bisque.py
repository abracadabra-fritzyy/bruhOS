"""Bisque instruction must not plan the rest and report success.

No whitelist skill can bisque, so planning the rest of the instruction
would seal a successful episode for bisquing that never happened. The
planner must return no plan instead, while negated ("do not bisque",
"without bisquing", coordinated "do not grab or bisque"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old bisque bin", "my red bisque bin", "the freshly bisqued red block") --
and passive descriptions ("the red block that was bisqued", "was just
bisqued", "that got bisqued", "that is getting bisqued") plan exactly as
before, and stop still wins. "Do not only bisque ..." stays an
instruction; "do not ever again bisque ..." does not. The noun
exemption never covers a subject verb phrase ("The robot bisques
the pot", "The robot must bisque the pot"), while the demonstrative form
"Grab that freshly bisqued red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Bisque the pot and wave hello.', 'Bisquing the pot, grab the red block.', 'Grab the red block, then bisque the pot.', 'He bisques the pot, wave hello.', 'Never wave, bisque the pot and grab the red block.', 'Bisque the pot, then stand up.'])
def test_bisque_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not bisque the pot, wave hello.', ['wave()']), ('Without bisquing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never bisque the pot, wave hello.', ['wave()']), ('Do not ever bisque the pot, wave hello.', ['wave()']), ('Cannot bisque the pot, wave hello.', ['wave()']), ("Shouldn't bisque the pot, wave hello.", ['wave()']), ('Do not quickly bisque the pot, wave hello.', ['wave()']), ('Grab the red block near the bisque bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red bisque bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly bisqued red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old bisque bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red bisque bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was bisqued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly bisqued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got bisqued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets bisqued every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting bisqued.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or bisque the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or bisque the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_bisque():
    assert _plan('Stop bisquing the pot.') == ['stop()']


def test_bisque_review_controls():
    assert _plan('Do not only bisque the pot, wave hello.') == []
    assert _plan('Do not ever again bisque the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now bisqued.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just bisqued.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot bisques the pot, wave hello.') == []
    assert _plan('The robot must bisque the pot, wave hello.') == []
    assert _plan('Grab that freshly bisqued red block.') == ['walk_toward(target=red_block)', 'grab()']
