"""Kantha instruction must not plan the rest and report success.

No whitelist skill can kantha, so planning the rest of the instruction
would seal a successful episode for kanthaing that never happened. The
planner must return no plan instead, while negated ("do not kantha",
"without kanthaing", coordinated "do not grab or kantha"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old kantha bin", "my red kantha bin", "the freshly kanthaed red block") --
and passive descriptions ("the red block that was kanthaed", "was just
kanthaed", "that got kanthaed", "that is getting kanthaed") plan exactly as
before, and stop still wins. "Do not only kantha ..." stays an
instruction; "do not ever again kantha ..." does not. The noun
exemption never covers a subject verb phrase ("The robot kanthas
the cloth", "The robot must kantha the cloth"), while the demonstrative form
"Grab that freshly kanthaed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Kantha the cloth and wave hello.', 'Kanthaing the cloth, grab the red block.', 'Grab the red block, then kantha the cloth.', 'He kanthas the cloth, wave hello.', 'Never wave, kantha the cloth and grab the red block.', 'Kantha the cloth, then stand up.'])
def test_kantha_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not kantha the cloth, wave hello.', ['wave()']), ('Without kanthaing the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never kantha the cloth, wave hello.', ['wave()']), ('Do not ever kantha the cloth, wave hello.', ['wave()']), ('Cannot kantha the cloth, wave hello.', ['wave()']), ("Shouldn't kantha the cloth, wave hello.", ['wave()']), ('Do not quickly kantha the cloth, wave hello.', ['wave()']), ('Grab the red block near the kantha bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red kantha bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly kanthaed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old kantha bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red kantha bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was kanthaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly kanthaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got kanthaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets kanthaed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting kanthaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or kantha the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or kantha the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_kantha():
    assert _plan('Stop kanthaing the cloth.') == ['stop()']


def test_kantha_review_controls():
    assert _plan('Do not only kantha the cloth, wave hello.') == []
    assert _plan('Do not ever again kantha the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now kanthaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just kanthaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot kanthas the cloth, wave hello.') == []
    assert _plan('The robot must kantha the cloth, wave hello.') == []
    assert _plan('Grab that freshly kanthaed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or kantha the wall.', []), ('Do not merely kantha the wall, wave hello.', []), ('Do not simply kantha the wall, wave hello.', []), ('Do not solely kantha the wall, wave hello.', []), ('Grab the red block, neither wave nor kantha the wall.', ['wave()']), ('Refrain from kanthaing the wall, wave hello.', ['wave()']), ('Avoid kanthaing the wall, wave hello.', ['wave()']), ('Skip kanthaing the wall, wave hello.', ['wave()']), ('The robots in the lab kantha seams, wave hello.', []), ('The robots that work kantha seams, wave hello.', []), ('The police kantha trays, wave hello.', []), ('The alumni kantha trays, wave hello.', []), ('Do not grab the big red block near the blue box or kantha the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly kanthaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently kanthaed.', ['walk_toward(target=red_block)', 'grab()']), ('Kanthaing is slow, wave hello.', ['wave()']), ('Kantha bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots kantha seams, wave hello.', []), ('The big robots kantha seams, wave hello.', []), ('The robots quickly kantha seams, wave hello.', []), ('Do not just kantha the seam, wave hello.', ['wave()']), ('Do not now kantha the seam, wave hello.', ['wave()']), ('Grab the red block near the glass kantha bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children kantha hides, wave hello.', []), ('The robots do kantha hides, wave hello.', []), ('Do not grab the block, wave or kantha the wall, stand up.', []), ('The robots often kantha seams, wave hello.', []), ('The robots together kantha seams, wave hello.', [])])
def test_kantha_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
