"""Rasp instruction must not plan the rest and report success.

No whitelist skill can rasp, so planning the rest of the instruction
would seal a successful episode for rasping that never happened. The
planner must return no plan instead, while negated ("do not rasp",
"without rasping", coordinated "do not grab or rasp"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old rasp bin", "my red rasp bin", "the freshly rasped red block") --
and passive descriptions ("the red block that was rasped", "was just
rasped", "that got rasped", "that is getting rasped") plan exactly as
before, and stop still wins. "Do not only rasp ..." stays an
instruction; "do not ever again rasp ..." does not. The noun
exemption never covers a subject verb phrase ("The robot rasps
the wood", "The robot must rasp the wood"), while the demonstrative form
"Grab that freshly rasped red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Rasp the wood and wave hello.', 'Rasping the wood, grab the red block.', 'Grab the red block, then rasp the wood.', 'He rasps the wood, wave hello.', 'Never wave, rasp the wood and grab the red block.', 'Rasp the wood, then stand up.'])
def test_rasp_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not rasp the wood, wave hello.', ['wave()']), ('Without rasping the wood, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never rasp the wood, wave hello.', ['wave()']), ('Do not ever rasp the wood, wave hello.', ['wave()']), ('Cannot rasp the wood, wave hello.', ['wave()']), ("Shouldn't rasp the wood, wave hello.", ['wave()']), ('Do not quickly rasp the wood, wave hello.', ['wave()']), ('Grab the red block near the rasp bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red rasp bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly rasped red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old rasp bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red rasp bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was rasped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly rasped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got rasped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets rasped every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting rasped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or rasp the wood, stand up.', ['stand_up()']), ('Do not grab the big red block or rasp the wood, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_rasp():
    assert _plan('Stop rasping the wood.') == ['stop()']


def test_rasp_review_controls():
    assert _plan('Do not only rasp the wood, wave hello.') == []
    assert _plan('Do not ever again rasp the wood, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now rasped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just rasped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot rasps the wood, wave hello.') == []
    assert _plan('The robot must rasp the wood, wave hello.') == []
    assert _plan('Grab that freshly rasped red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or rasp the wall.', []), ('Do not merely rasp the wall, wave hello.', []), ('Do not simply rasp the wall, wave hello.', []), ('Do not solely rasp the wall, wave hello.', []), ('Grab the red block, neither wave nor rasp the wall.', ['wave()']), ('Refrain from rasping the wall, wave hello.', ['wave()']), ('Avoid rasping the wall, wave hello.', ['wave()']), ('Skip rasping the wall, wave hello.', ['wave()']), ('The robots in the lab rasp seams, wave hello.', []), ('The robots that work rasp seams, wave hello.', []), ('The police rasp trays, wave hello.', []), ('The alumni rasp trays, wave hello.', []), ('Do not grab the big red block near the blue box or rasp the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly rasped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently rasped.', ['walk_toward(target=red_block)', 'grab()']), ('Rasping is slow, wave hello.', ['wave()']), ('Rasp bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots rasp seams, wave hello.', []), ('The big robots rasp seams, wave hello.', []), ('The robots quickly rasp seams, wave hello.', []), ('Do not just rasp the seam, wave hello.', ['wave()']), ('Do not now rasp the seam, wave hello.', ['wave()']), ('Grab the red block near the glass rasp bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children rasp hides, wave hello.', []), ('The robots do rasp hides, wave hello.', []), ('Do not grab the block, wave or rasp the wall, stand up.', []), ('The robots often rasp seams, wave hello.', []), ('The robots together rasp seams, wave hello.', [])])
def test_rasp_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
