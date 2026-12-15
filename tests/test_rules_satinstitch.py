"""Satinstitch instruction must not plan the rest and report success.

No whitelist skill can satinstitch, so planning the rest of the instruction
would seal a successful episode for satinstitching that never happened. The
planner must return no plan instead, while negated ("do not satinstitch",
"without satinstitching", coordinated "do not grab or satinstitch"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old satinstitch bin", "my red satinstitch bin", "the freshly satinstitched red block") --
and passive descriptions ("the red block that was satinstitched", "was just
satinstitched", "that got satinstitched", "that is getting satinstitched") plan exactly as
before, and stop still wins. "Do not only satinstitch ..." stays an
instruction; "do not ever again satinstitch ..." does not. The noun
exemption never covers a subject verb phrase ("The robot satinstitches
the cloth", "The robot must satinstitch the cloth"), while the demonstrative form
"Grab that freshly satinstitched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Satinstitch the cloth and wave hello.', 'Satinstitching the cloth, grab the red block.', 'Grab the red block, then satinstitch the cloth.', 'He satinstitches the cloth, wave hello.', 'Never wave, satinstitch the cloth and grab the red block.', 'Satinstitch the cloth, then stand up.'])
def test_satinstitch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not satinstitch the cloth, wave hello.', ['wave()']), ('Without satinstitching the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never satinstitch the cloth, wave hello.', ['wave()']), ('Do not ever satinstitch the cloth, wave hello.', ['wave()']), ('Cannot satinstitch the cloth, wave hello.', ['wave()']), ("Shouldn't satinstitch the cloth, wave hello.", ['wave()']), ('Do not quickly satinstitch the cloth, wave hello.', ['wave()']), ('Grab the red block near the satinstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red satinstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly satinstitched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old satinstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red satinstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was satinstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly satinstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got satinstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets satinstitched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting satinstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or satinstitch the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or satinstitch the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_satinstitch():
    assert _plan('Stop satinstitching the cloth.') == ['stop()']


def test_satinstitch_review_controls():
    assert _plan('Do not only satinstitch the cloth, wave hello.') == []
    assert _plan('Do not ever again satinstitch the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now satinstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just satinstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot satinstitches the cloth, wave hello.') == []
    assert _plan('The robot must satinstitch the cloth, wave hello.') == []
    assert _plan('Grab that freshly satinstitched red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or satinstitch the wall.', []), ('Do not merely satinstitch the wall, wave hello.', []), ('Do not simply satinstitch the wall, wave hello.', []), ('Do not solely satinstitch the wall, wave hello.', []), ('Grab the red block, neither wave nor satinstitch the wall.', ['wave()']), ('Refrain from satinstitching the wall, wave hello.', ['wave()']), ('Avoid satinstitching the wall, wave hello.', ['wave()']), ('Skip satinstitching the wall, wave hello.', ['wave()']), ('The robots in the lab satinstitch seams, wave hello.', []), ('The robots that work satinstitch seams, wave hello.', []), ('The police satinstitch trays, wave hello.', []), ('The alumni satinstitch trays, wave hello.', []), ('Do not grab the big red block near the blue box or satinstitch the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly satinstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently satinstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Satinstitching is slow, wave hello.', ['wave()']), ('Satinstitch bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots satinstitch seams, wave hello.', []), ('The big robots satinstitch seams, wave hello.', []), ('The robots quickly satinstitch seams, wave hello.', []), ('Do not just satinstitch the seam, wave hello.', ['wave()']), ('Do not now satinstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the glass satinstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children satinstitch hides, wave hello.', []), ('The robots do satinstitch hides, wave hello.', []), ('Do not grab the block, wave or satinstitch the wall, stand up.', []), ('The robots often satinstitch seams, wave hello.', []), ('The robots together satinstitch seams, wave hello.', [])])
def test_satinstitch_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
