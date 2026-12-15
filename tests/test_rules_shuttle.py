"""Shuttle instruction must not plan the rest and report success.

No whitelist skill can shuttle, so planning the rest of the instruction
would seal a successful episode for shuttling that never happened. The
planner must return no plan instead, while negated ("do not shuttle",
"without shuttling", coordinated "do not grab or shuttle"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old shuttle bin", "my red shuttle bin", "the freshly shuttled red block") --
and passive descriptions ("the red block that was shuttled", "was just
shuttled", "that got shuttled", "that is getting shuttled") plan exactly as
before, and stop still wins. "Do not only shuttle ..." stays an
instruction; "do not ever again shuttle ..." does not. The noun
exemption never covers a subject verb phrase ("The robot shuttles
the loom", "The robot must shuttle the loom"), while the demonstrative form
"Grab that freshly shuttled red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Shuttle the loom and wave hello.', 'Shuttling the loom, grab the red block.', 'Grab the red block, then shuttle the loom.', 'He shuttles the loom, wave hello.', 'Never wave, shuttle the loom and grab the red block.', 'Shuttle the loom, then stand up.'])
def test_shuttle_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not shuttle the loom, wave hello.', ['wave()']), ('Without shuttling the loom, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never shuttle the loom, wave hello.', ['wave()']), ('Do not ever shuttle the loom, wave hello.', ['wave()']), ('Cannot shuttle the loom, wave hello.', ['wave()']), ("Shouldn't shuttle the loom, wave hello.", ['wave()']), ('Do not quickly shuttle the loom, wave hello.', ['wave()']), ('Grab the red block near the shuttle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shuttle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly shuttled red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old shuttle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red shuttle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was shuttled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly shuttled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got shuttled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets shuttled every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting shuttled.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or shuttle the loom, stand up.', ['stand_up()']), ('Do not grab the big red block or shuttle the loom, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_shuttle():
    assert _plan('Stop shuttling the loom.') == ['stop()']


def test_shuttle_review_controls():
    assert _plan('Do not only shuttle the loom, wave hello.') == []
    assert _plan('Do not ever again shuttle the loom, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now shuttled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just shuttled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot shuttles the loom, wave hello.') == []
    assert _plan('The robot must shuttle the loom, wave hello.') == []
    assert _plan('Grab that freshly shuttled red block.') == ['walk_toward(target=red_block)', 'grab()']
