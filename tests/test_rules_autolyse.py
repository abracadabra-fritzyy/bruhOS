"""Autolyse instruction must not plan the rest and report success.

No whitelist skill can autolyse, so planning the rest of the instruction
would seal a successful episode for autolysing that never happened. The
planner must return no plan instead, while negated ("do not autolyse",
"without autolysing", coordinated "do not grab or autolyse"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old autolyse bin", "my red autolyse bin", "the freshly autolysed red block") --
and passive descriptions ("the red block that was autolysed", "was just
autolysed", "that got autolysed", "that is getting autolysed") plan exactly as
before, and stop still wins. "Do not only autolyse ..." stays an
instruction; "do not ever again autolyse ..." does not. The noun
exemption never covers a subject verb phrase ("The robot autolyses
the dough", "The robot must autolyse the dough"), while the demonstrative form
"Grab that freshly autolysed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Autolyse the dough and wave hello.', 'Autolysing the dough, grab the red block.', 'Grab the red block, then autolyse the dough.', 'He autolyses the dough, wave hello.', 'Never wave, autolyse the dough and grab the red block.', 'Autolyse the dough, then stand up.'])
def test_autolyse_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not autolyse the dough, wave hello.', ['wave()']), ('Without autolysing the dough, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never autolyse the dough, wave hello.', ['wave()']), ('Do not ever autolyse the dough, wave hello.', ['wave()']), ('Cannot autolyse the dough, wave hello.', ['wave()']), ("Shouldn't autolyse the dough, wave hello.", ['wave()']), ('Do not quickly autolyse the dough, wave hello.', ['wave()']), ('Grab the red block near the autolyse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red autolyse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly autolysed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old autolyse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red autolyse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was autolysed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly autolysed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got autolysed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets autolysed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting autolysed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or autolyse the dough, stand up.', ['stand_up()']), ('Do not grab the big red block or autolyse the dough, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_autolyse():
    assert _plan('Stop autolysing the dough.') == ['stop()']


def test_autolyse_review_controls():
    assert _plan('Do not only autolyse the dough, wave hello.') == []
    assert _plan('Do not ever again autolyse the dough, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now autolysed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just autolysed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot autolyses the dough, wave hello.') == []
    assert _plan('The robot must autolyse the dough, wave hello.') == []
    assert _plan('Grab that freshly autolysed red block.') == ['walk_toward(target=red_block)', 'grab()']
