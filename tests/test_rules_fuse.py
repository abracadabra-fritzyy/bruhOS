"""Fuse instruction must not plan the rest and report success.

No whitelist skill can fuse, so planning the rest of the instruction
would seal a successful episode for fusing that never happened. The
planner must return no plan instead, while negated ("do not fuse",
"without fusing", coordinated "do not grab or fuse"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old fuse bin", "my red fuse bin", "the freshly fused red block") --
and passive descriptions ("the red block that was fused", "was just
fused", "that got fused", "that is getting fused") plan exactly as
before, and stop still wins. "Do not only fuse ..." stays an
instruction; "do not ever again fuse ..." does not. The noun
exemption never covers a subject verb phrase ("The robot fuses
the interlining", "The robot must fuse the interlining"), while the demonstrative form
"Grab that freshly fused red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Fuse the interlining and wave hello.', 'Fusing the interlining, grab the red block.', 'Grab the red block, then fuse the interlining.', 'He fuses the interlining, wave hello.', 'Never wave, fuse the interlining and grab the red block.', 'Fuse the interlining, then stand up.'])
def test_fuse_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not fuse the interlining, wave hello.', ['wave()']), ('Without fusing the interlining, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never fuse the interlining, wave hello.', ['wave()']), ('Do not ever fuse the interlining, wave hello.', ['wave()']), ('Cannot fuse the interlining, wave hello.', ['wave()']), ("Shouldn't fuse the interlining, wave hello.", ['wave()']), ('Do not quickly fuse the interlining, wave hello.', ['wave()']), ('Grab the red block near the fuse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red fuse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly fused red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old fuse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red fuse bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was fused.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly fused.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got fused.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets fused every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting fused.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or fuse the interlining, stand up.', ['stand_up()']), ('Do not grab the big red block or fuse the interlining, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_fuse():
    assert _plan('Stop fusing the interlining.') == ['stop()']


def test_fuse_review_controls():
    assert _plan('Do not only fuse the interlining, wave hello.') == []
    assert _plan('Do not ever again fuse the interlining, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now fused.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just fused.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot fuses the interlining, wave hello.') == []
    assert _plan('The robot must fuse the interlining, wave hello.') == []
    assert _plan('Grab that freshly fused red block.') == ['walk_toward(target=red_block)', 'grab()']
