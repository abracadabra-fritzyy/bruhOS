"""Tabletweave instruction must not plan the rest and report success.

No whitelist skill can tabletweave, so planning the rest of the instruction
would seal a successful episode for tabletweaving that never happened. The
planner must return no plan instead, while negated ("do not tabletweave",
"without tabletweaving", coordinated "do not grab or tabletweave"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tabletweave bin", "my red tabletweave bin", "the freshly tabletwoven red block") --
and passive descriptions ("the red block that was tabletwoven", "was just
tabletwoven", "that got tabletwoven", "that is getting tabletwoven") plan exactly as
before, and stop still wins. "Do not only tabletweave ..." stays an
instruction; "do not ever again tabletweave ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tabletweaves
the band", "The robot must tabletweave the band"), while the demonstrative form
"Grab that freshly tabletwoven red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tabletweave the band and wave hello.', 'Tabletweaving the band, grab the red block.', 'Grab the red block, then tabletweave the band.', 'He tabletweaves the band, wave hello.', 'Never wave, tabletweave the band and grab the red block.', 'Tabletweave the band, then stand up.'])
def test_tabletweave_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tabletweave the band, wave hello.', ['wave()']), ('Without tabletweaving the band, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tabletweave the band, wave hello.', ['wave()']), ('Do not ever tabletweave the band, wave hello.', ['wave()']), ('Cannot tabletweave the band, wave hello.', ['wave()']), ("Shouldn't tabletweave the band, wave hello.", ['wave()']), ('Do not quickly tabletweave the band, wave hello.', ['wave()']), ('Grab the red block near the tabletweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tabletweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly tabletwoven red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tabletweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tabletweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was tabletwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly tabletwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got tabletwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets tabletwoven every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting tabletwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tabletweave the band, stand up.', ['stand_up()']), ('Do not grab the big red block or tabletweave the band, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tabletweave():
    assert _plan('Stop tabletweaving the band.') == ['stop()']


def test_tabletweave_review_controls():
    assert _plan('Do not only tabletweave the band, wave hello.') == []
    assert _plan('Do not ever again tabletweave the band, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now tabletwoven.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just tabletwoven.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tabletweaves the band, wave hello.') == []
    assert _plan('The robot must tabletweave the band, wave hello.') == []
    assert _plan('Grab that freshly tabletwoven red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tabletweave the wall.', []), ('Do not merely tabletweave the wall, wave hello.', []), ('Do not simply tabletweave the wall, wave hello.', []), ('Do not solely tabletweave the wall, wave hello.', []), ('Grab the red block, neither wave nor tabletweave the wall.', ['wave()']), ('Refrain from tabletweaving the wall, wave hello.', ['wave()']), ('Avoid tabletweaving the wall, wave hello.', ['wave()']), ('Skip tabletweaving the wall, wave hello.', ['wave()']), ('The robots in the lab tabletweave seams, wave hello.', []), ('The robots that work tabletweave seams, wave hello.', []), ('The police tabletweave trays, wave hello.', []), ('The alumni tabletweave trays, wave hello.', []), ('Do not grab the big red block near the blue box or tabletweave the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly tabletwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently tabletwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Tabletweaving is slow, wave hello.', ['wave()']), ('Tabletweave bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tabletweave seams, wave hello.', []), ('The big robots tabletweave seams, wave hello.', []), ('The robots quickly tabletweave seams, wave hello.', []), ('Do not just tabletweave the seam, wave hello.', ['wave()']), ('Do not now tabletweave the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tabletweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tabletweave hides, wave hello.', []), ('The robots do tabletweave hides, wave hello.', []), ('Do not grab the block, wave or tabletweave the wall, stand up.', []), ('The robots often tabletweave seams, wave hello.', []), ('The robots together tabletweave seams, wave hello.', [])])
def test_tabletweave_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
