"""Quartersaw instruction must not plan the rest and report success.

No whitelist skill can quartersaw, so planning the rest of the instruction
would seal a successful episode for quartersawing that never happened. The
planner must return no plan instead, while negated ("do not quartersaw",
"without quartersawing", coordinated "do not grab or quartersaw"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old quartersaw bin", "my red quartersaw bin", "the freshly quartersawed red block") --
and passive descriptions ("the red block that was quartersawed", "was just
quartersawed", "that got quartersawed", "that is getting quartersawed") plan exactly as
before, and stop still wins. "Do not only quartersaw ..." stays an
instruction; "do not ever again quartersaw ..." does not. The noun
exemption never covers a subject verb phrase ("The robot quartersaws
the log", "The robot must quartersaw the log"), while the demonstrative form
"Grab that freshly quartersawed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Quartersaw the log and wave hello.', 'Quartersawing the log, grab the red block.', 'Grab the red block, then quartersaw the log.', 'He quartersaws the log, wave hello.', 'Never wave, quartersaw the log and grab the red block.', 'Quartersaw the log, then stand up.'])
def test_quartersaw_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not quartersaw the log, wave hello.', ['wave()']), ('Without quartersawing the log, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never quartersaw the log, wave hello.', ['wave()']), ('Do not ever quartersaw the log, wave hello.', ['wave()']), ('Cannot quartersaw the log, wave hello.', ['wave()']), ("Shouldn't quartersaw the log, wave hello.", ['wave()']), ('Do not quickly quartersaw the log, wave hello.', ['wave()']), ('Grab the red block near the quartersaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red quartersaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly quartersawed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old quartersaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red quartersaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was quartersawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly quartersawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got quartersawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets quartersawed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting quartersawed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or quartersaw the log, stand up.', ['stand_up()']), ('Do not grab the big red block or quartersaw the log, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_quartersaw():
    assert _plan('Stop quartersawing the log.') == ['stop()']


def test_quartersaw_review_controls():
    assert _plan('Do not only quartersaw the log, wave hello.') == []
    assert _plan('Do not ever again quartersaw the log, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now quartersawed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just quartersawed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot quartersaws the log, wave hello.') == []
    assert _plan('The robot must quartersaw the log, wave hello.') == []
    assert _plan('Grab that freshly quartersawed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or quartersaw the wall.', []), ('Do not merely quartersaw the wall, wave hello.', []), ('Do not simply quartersaw the wall, wave hello.', []), ('Do not solely quartersaw the wall, wave hello.', []), ('Grab the red block, neither wave nor quartersaw the wall.', ['wave()']), ('Refrain from quartersawing the wall, wave hello.', ['wave()']), ('Avoid quartersawing the wall, wave hello.', ['wave()']), ('Skip quartersawing the wall, wave hello.', ['wave()']), ('The robots in the lab quartersaw seams, wave hello.', []), ('The robots that work quartersaw seams, wave hello.', []), ('The police quartersaw trays, wave hello.', []), ('The alumni quartersaw trays, wave hello.', []), ('Do not grab the big red block near the blue box or quartersaw the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly quartersawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently quartersawed.', ['walk_toward(target=red_block)', 'grab()']), ('Quartersawing is slow, wave hello.', ['wave()']), ('Quartersaw bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots quartersaw seams, wave hello.', []), ('The big robots quartersaw seams, wave hello.', []), ('The robots quickly quartersaw seams, wave hello.', []), ('Do not just quartersaw the seam, wave hello.', ['wave()']), ('Do not now quartersaw the seam, wave hello.', ['wave()']), ('Grab the red block near the glass quartersaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children quartersaw hides, wave hello.', []), ('The robots do quartersaw hides, wave hello.', []), ('Do not grab the block, wave or quartersaw the wall, stand up.', []), ('The robots often quartersaw seams, wave hello.', []), ('The robots together quartersaw seams, wave hello.', [])])
def test_quartersaw_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
