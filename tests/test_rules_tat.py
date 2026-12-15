"""Tat instruction must not plan the rest and report success.

No whitelist skill can tat, so planning the rest of the instruction
would seal a successful episode for tatting that never happened. The
planner must return no plan instead, while negated ("do not tat",
"without tatting", coordinated "do not grab or tat"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tat bin", "my red tat bin", "the freshly tatted red block") --
and passive descriptions ("the red block that was tatted", "was just
tatted", "that got tatted", "that is getting tatted") plan exactly as
before, and stop still wins. "Do not only tat ..." stays an
instruction; "do not ever again tat ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tats
the lace", "The robot must tat the lace"), while the demonstrative form
"Grab that freshly tatted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tat the lace and wave hello.', 'Tatting the lace, grab the red block.', 'Grab the red block, then tat the lace.', 'He tats the lace, wave hello.', 'Never wave, tat the lace and grab the red block.', 'Tat the lace, then stand up.'])
def test_tat_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tat the lace, wave hello.', ['wave()']), ('Without tatting the lace, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tat the lace, wave hello.', ['wave()']), ('Do not ever tat the lace, wave hello.', ['wave()']), ('Cannot tat the lace, wave hello.', ['wave()']), ("Shouldn't tat the lace, wave hello.", ['wave()']), ('Do not quickly tat the lace, wave hello.', ['wave()']), ('Grab the red block near the tat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly tatted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was tatted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly tatted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got tatted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets tatted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting tatted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tat the lace, stand up.', ['stand_up()']), ('Do not grab the big red block or tat the lace, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tat():
    assert _plan('Stop tatting the lace.') == ['stop()']


def test_tat_review_controls():
    assert _plan('Do not only tat the lace, wave hello.') == []
    assert _plan('Do not ever again tat the lace, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now tatted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just tatted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tats the lace, wave hello.') == []
    assert _plan('The robot must tat the lace, wave hello.') == []
    assert _plan('Grab that freshly tatted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tat the wall.', []), ('Do not merely tat the wall, wave hello.', []), ('Do not simply tat the wall, wave hello.', []), ('Do not solely tat the wall, wave hello.', []), ('Do not grab or tat the wall, wave hello.', ['wave()']), ('Do not grab the big red block or tat the wall, wave hello.', ['wave()']), ('The robots tat seams, wave hello.', []), ('The big robots tat seams, wave hello.', []), ('The robots quickly tat seams, wave hello.', []), ('Do not just tat the seam, wave hello.', ['wave()']), ('Do not now tat the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tat bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tat hides, wave hello.', []), ('The robots do tat hides, wave hello.', []), ('Do not grab the block, wave or tat the wall, stand up.', [])])
def test_tat_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tat the wall.', []), ('Do not merely tat the wall, wave hello.', []), ('Do not simply tat the wall, wave hello.', []), ('Do not solely tat the wall, wave hello.', []), ('Do not grab or tat the wall, wave hello.', ['wave()']), ('Do not grab the big red block or tat the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor tat the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from tatting the wall, wave hello.', ['wave()']), ('Avoid tatting the wall, wave hello.', ['wave()']), ('Skip tatting the wall, wave hello.', ['wave()']), ('The robots tat seams, wave hello.', []), ('The big robots tat seams, wave hello.', []), ('The robots quickly tat seams, wave hello.', []), ('Do not just tat the seam, wave hello.', ['wave()']), ('Do not now tat the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tat bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tat hides, wave hello.', []), ('The robots do tat hides, wave hello.', []), ('Do not grab the block, wave or tat the wall, stand up.', []), ('The robots often tat seams, wave hello.', []), ('The robots together tat seams, wave hello.', [])])
def test_tat_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
