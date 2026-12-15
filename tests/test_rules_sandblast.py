"""Sandblast instruction must not plan the rest and report success.

No whitelist skill can sandblast, so planning the rest of the instruction
would seal a successful episode for sandblasting that never happened. The
planner must return no plan instead, while negated ("do not sandblast",
"without sandblasting", coordinated "do not grab or sandblast"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old sandblast bin", "my red sandblast bin", "the freshly sandblasted red block") --
and passive descriptions ("the red block that was sandblasted", "was just
sandblasted", "that got sandblasted", "that is getting sandblasted") plan exactly as
before, and stop still wins. "Do not only sandblast ..." stays an
instruction; "do not ever again sandblast ..." does not. The noun
exemption never covers a subject verb phrase ("The robot sandblasts
the panel", "The robot must sandblast the panel"), while the demonstrative form
"Grab that freshly sandblasted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Sandblast the panel and wave hello.', 'Sandblasting the panel, grab the red block.', 'Grab the red block, then sandblast the panel.', 'He sandblasts the panel, wave hello.', 'Never wave, sandblast the panel and grab the red block.', 'Sandblast the panel, then stand up.'])
def test_sandblast_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not sandblast the panel, wave hello.', ['wave()']), ('Without sandblasting the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never sandblast the panel, wave hello.', ['wave()']), ('Do not ever sandblast the panel, wave hello.', ['wave()']), ('Cannot sandblast the panel, wave hello.', ['wave()']), ("Shouldn't sandblast the panel, wave hello.", ['wave()']), ('Do not quickly sandblast the panel, wave hello.', ['wave()']), ('Grab the red block near the sandblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red sandblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly sandblasted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old sandblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red sandblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was sandblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly sandblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got sandblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets sandblasted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting sandblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or sandblast the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or sandblast the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_sandblast():
    assert _plan('Stop sandblasting the panel.') == ['stop()']


def test_sandblast_review_controls():
    assert _plan('Do not only sandblast the panel, wave hello.') == []
    assert _plan('Do not ever again sandblast the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now sandblasted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just sandblasted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot sandblasts the panel, wave hello.') == []
    assert _plan('The robot must sandblast the panel, wave hello.') == []
    assert _plan('Grab that freshly sandblasted red block.') == ['walk_toward(target=red_block)', 'grab()']
