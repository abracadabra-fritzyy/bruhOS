"""Batik instruction must not plan the rest and report success.

No whitelist skill can batik, so planning the rest of the instruction
would seal a successful episode for batiking that never happened. The
planner must return no plan instead, while negated ("do not batik",
"without batiking", coordinated "do not grab or batik"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old batik bin", "my red batik bin", "the freshly batiked red block") --
and passive descriptions ("the red block that was batiked", "was just
batiked", "that got batiked", "that is getting batiked") plan exactly as
before, and stop still wins. "Do not only batik ..." stays an
instruction; "do not ever again batik ..." does not. The noun
exemption never covers a subject verb phrase ("The robot batiks
the cloth", "The robot must batik the cloth"), while the demonstrative form
"Grab that freshly batiked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Batik the cloth and wave hello.', 'Batiking the cloth, grab the red block.', 'Grab the red block, then batik the cloth.', 'He batiks the cloth, wave hello.', 'Never wave, batik the cloth and grab the red block.', 'Batik the cloth, then stand up.'])
def test_batik_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not batik the cloth, wave hello.', ['wave()']), ('Without batiking the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never batik the cloth, wave hello.', ['wave()']), ('Do not ever batik the cloth, wave hello.', ['wave()']), ('Cannot batik the cloth, wave hello.', ['wave()']), ("Shouldn't batik the cloth, wave hello.", ['wave()']), ('Do not quickly batik the cloth, wave hello.', ['wave()']), ('Grab the red block near the batik bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red batik bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly batiked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old batik bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red batik bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was batiked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly batiked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got batiked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets batiked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting batiked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or batik the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or batik the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_batik():
    assert _plan('Stop batiking the cloth.') == ['stop()']


def test_batik_review_controls():
    assert _plan('Do not only batik the cloth, wave hello.') == []
    assert _plan('Do not ever again batik the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now batiked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just batiked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot batiks the cloth, wave hello.') == []
    assert _plan('The robot must batik the cloth, wave hello.') == []
    assert _plan('Grab that freshly batiked red block.') == ['walk_toward(target=red_block)', 'grab()']
