"""Riddle instruction must not plan the rest and report success.

No whitelist skill can riddle, so planning the rest of the instruction
would seal a successful episode for riddling that never happened. The
planner must return no plan instead, while negated ("do not riddle",
"without riddling", coordinated "do not grab or riddle"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old riddle bin", "my red riddle bin", "the freshly riddled red block") --
and passive descriptions ("the red block that was riddled", "was just
riddled", "that got riddled", "that is getting riddled") plan exactly as
before, and stop still wins. "Do not only riddle ..." stays an
instruction; "do not ever again riddle ..." does not. The noun
exemption never covers a subject verb phrase ("The robot riddles
the bottles", "The robot must riddle the bottles"), while the demonstrative form
"Grab that freshly riddled red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Riddle the bottles and wave hello.', 'Riddling the bottles, grab the red block.', 'Grab the red block, then riddle the bottles.', 'He riddles the bottles, wave hello.', 'Never wave, riddle the bottles and grab the red block.', 'Riddle the bottles, then stand up.'])
def test_riddle_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not riddle the bottles, wave hello.', ['wave()']), ('Without riddling the bottles, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never riddle the bottles, wave hello.', ['wave()']), ('Do not ever riddle the bottles, wave hello.', ['wave()']), ('Cannot riddle the bottles, wave hello.', ['wave()']), ("Shouldn't riddle the bottles, wave hello.", ['wave()']), ('Do not quickly riddle the bottles, wave hello.', ['wave()']), ('Grab the red block near the riddle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red riddle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly riddled red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old riddle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red riddle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was riddled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly riddled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got riddled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets riddled every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting riddled.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or riddle the bottles, stand up.', ['stand_up()']), ('Do not grab the big red block or riddle the bottles, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_riddle():
    assert _plan('Stop riddling the bottles.') == ['stop()']


def test_riddle_review_controls():
    assert _plan('Do not only riddle the bottles, wave hello.') == []
    assert _plan('Do not ever again riddle the bottles, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now riddled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just riddled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot riddles the bottles, wave hello.') == []
    assert _plan('The robot must riddle the bottles, wave hello.') == []
    assert _plan('Grab that freshly riddled red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or riddle the wall.', []), ('Do not merely riddle the wall, wave hello.', []), ('Do not simply riddle the wall, wave hello.', []), ('Do not solely riddle the wall, wave hello.', []), ('Do not grab or riddle the wall, wave hello.', ['wave()']), ('Do not grab the big red block or riddle the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor riddle the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from riddling the wall, wave hello.', ['wave()']), ('Avoid riddling the wall, wave hello.', ['wave()']), ('Skip riddling the wall, wave hello.', ['wave()']), ('The robots in the lab riddle seams, wave hello.', []), ('The robots that work riddle seams, wave hello.', []), ('The police riddle trays, wave hello.', []), ('The alumni riddle trays, wave hello.', []), ('Do not grab the big red block near the blue box or riddle the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly riddled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently riddled.', ['walk_toward(target=red_block)', 'grab()']), ('Riddling is slow, wave hello.', ['wave()']), ('Riddle bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the riddles.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining riddled, wave hello.', []), ('Do a riddle wave.', []), ('Do not grab and riddle the wall, wave hello.', ['wave()']), ('Do not under any circumstances riddle the wall, wave hello.', ['wave()']), ('Ri ddle the wall and wave hello.', []), ('Do not ri ddle the wall, wave hello.', ['wave()']), ('Grab the red block and use the riddle on it.', []), ('Grab the red block and apply the riddle to it.', []), ('Wave hello and pour the riddle on the block.', []), ('Grab the red block near the riddle on the table.', ['walk_toward(target=red_block)', 'grab()']), ('The robots riddle seams, wave hello.', []), ('The big robots riddle seams, wave hello.', []), ('The robots quickly riddle seams, wave hello.', []), ('Do not just riddle the seam, wave hello.', ['wave()']), ('Do not now riddle the seam, wave hello.', ['wave()']), ('Grab the red block near the glass riddle bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children riddle hides, wave hello.', []), ('The robots do riddle hides, wave hello.', []), ('Do not grab the block, wave or riddle the wall, stand up.', []), ('The robots often riddle seams, wave hello.', []), ('The robots together riddle seams, wave hello.', [])])
def test_riddle_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
