"""Warp instruction must not plan the rest and report success.

No whitelist skill can warp, so planning the rest of the instruction
would seal a successful episode for warping that never happened. The
planner must return no plan instead, while negated ("do not warp",
"without warping", coordinated "do not grab or warp"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old warp bin", "my red warp bin", "the freshly warped red block") --
and passive descriptions ("the red block that was warped", "was just
warped", "that got warped", "that is getting warped") plan exactly as
before, and stop still wins. "Do not only warp ..." stays an
instruction; "do not ever again warp ..." does not. The noun
exemption never covers a subject verb phrase ("The robot warps
the loom", "The robot must warp the loom"), while the demonstrative form
"Grab that freshly warped red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Warp the loom and wave hello.', 'Warping the loom, grab the red block.', 'Grab the red block, then warp the loom.', 'He warps the loom, wave hello.', 'Never wave, warp the loom and grab the red block.', 'Warp the loom, then stand up.'])
def test_warp_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not warp the loom, wave hello.', ['wave()']), ('Without warping the loom, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never warp the loom, wave hello.', ['wave()']), ('Do not ever warp the loom, wave hello.', ['wave()']), ('Cannot warp the loom, wave hello.', ['wave()']), ("Shouldn't warp the loom, wave hello.", ['wave()']), ('Do not quickly warp the loom, wave hello.', ['wave()']), ('Grab the red block near the warp bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red warp bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly warped red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old warp bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red warp bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was warped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly warped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got warped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets warped every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting warped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or warp the loom, stand up.', ['stand_up()']), ('Do not grab the big red block or warp the loom, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_warp():
    assert _plan('Stop warping the loom.') == ['stop()']


def test_warp_review_controls():
    assert _plan('Do not only warp the loom, wave hello.') == []
    assert _plan('Do not ever again warp the loom, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now warped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just warped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot warps the loom, wave hello.') == []
    assert _plan('The robot must warp the loom, wave hello.') == []
    assert _plan('Grab that freshly warped red block.') == ['walk_toward(target=red_block)', 'grab()']
