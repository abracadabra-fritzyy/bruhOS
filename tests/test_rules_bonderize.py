"""Bonderize instruction must not plan the rest and report success.

No whitelist skill can bonderize, so planning the rest of the instruction
would seal a successful episode for bonderizing that never happened. The
planner must return no plan instead, while negated ("do not bonderize",
"without bonderizing", coordinated "do not grab or bonderize"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old bonderize bin", "my red bonderize bin", "the freshly bonderized red block") --
and passive descriptions ("the red block that was bonderized", "was just
bonderized", "that got bonderized", "that is getting bonderized") plan exactly as
before, and stop still wins. "Do not only bonderize ..." stays an
instruction; "do not ever again bonderize ..." does not. The noun
exemption never covers a subject verb phrase ("The robot bonderizes
the steel", "The robot must bonderize the steel"), while the demonstrative form
"Grab that freshly bonderized red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Bonderize the steel and wave hello.', 'Bonderizing the steel, grab the red block.', 'Grab the red block, then bonderize the steel.', 'He bonderizes the steel, wave hello.', 'Never wave, bonderize the steel and grab the red block.', 'Bonderize the steel, then stand up.'])
def test_bonderize_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not bonderize the steel, wave hello.', ['wave()']), ('Without bonderizing the steel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never bonderize the steel, wave hello.', ['wave()']), ('Do not ever bonderize the steel, wave hello.', ['wave()']), ('Cannot bonderize the steel, wave hello.', ['wave()']), ("Shouldn't bonderize the steel, wave hello.", ['wave()']), ('Do not quickly bonderize the steel, wave hello.', ['wave()']), ('Grab the red block near the bonderize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red bonderize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly bonderized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old bonderize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red bonderize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was bonderized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly bonderized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got bonderized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets bonderized every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting bonderized.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or bonderize the steel, stand up.', ['stand_up()']), ('Do not grab the big red block or bonderize the steel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_bonderize():
    assert _plan('Stop bonderizing the steel.') == ['stop()']


def test_bonderize_review_controls():
    assert _plan('Do not only bonderize the steel, wave hello.') == []
    assert _plan('Do not ever again bonderize the steel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now bonderized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just bonderized.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot bonderizes the steel, wave hello.') == []
    assert _plan('The robot must bonderize the steel, wave hello.') == []
    assert _plan('Grab that freshly bonderized red block.') == ['walk_toward(target=red_block)', 'grab()']
