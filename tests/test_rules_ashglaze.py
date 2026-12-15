"""Ashglaze instruction must not plan the rest and report success.

No whitelist skill can ashglaze, so planning the rest of the instruction
would seal a successful episode for ashglazing that never happened. The
planner must return no plan instead, while negated ("do not ashglaze",
"without ashglazing", coordinated "do not grab or ashglaze"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old ashglaze bin", "my red ashglaze bin", "the freshly ashglazed red block") --
and passive descriptions ("the red block that was ashglazed", "was just
ashglazed", "that got ashglazed", "that is getting ashglazed") plan exactly as
before, and stop still wins. "Do not only ashglaze ..." stays an
instruction; "do not ever again ashglaze ..." does not. The noun
exemption never covers a subject verb phrase ("The robot ashglazes
the pot", "The robot must ashglaze the pot"), while the demonstrative form
"Grab that freshly ashglazed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Ashglaze the pot and wave hello.', 'Ashglazing the pot, grab the red block.', 'Grab the red block, then ashglaze the pot.', 'He ashglazes the pot, wave hello.', 'Never wave, ashglaze the pot and grab the red block.', 'Ashglaze the pot, then stand up.'])
def test_ashglaze_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ashglaze the pot, wave hello.', ['wave()']), ('Without ashglazing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never ashglaze the pot, wave hello.', ['wave()']), ('Do not ever ashglaze the pot, wave hello.', ['wave()']), ('Cannot ashglaze the pot, wave hello.', ['wave()']), ("Shouldn't ashglaze the pot, wave hello.", ['wave()']), ('Do not quickly ashglaze the pot, wave hello.', ['wave()']), ('Grab the red block near the ashglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red ashglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly ashglazed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old ashglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red ashglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets ashglazed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or ashglaze the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or ashglaze the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_ashglaze():
    assert _plan('Stop ashglazing the pot.') == ['stop()']


def test_ashglaze_review_controls():
    assert _plan('Do not only ashglaze the pot, wave hello.') == []
    assert _plan('Do not ever again ashglaze the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now ashglazed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just ashglazed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot ashglazes the pot, wave hello.') == []
    assert _plan('The robot must ashglaze the pot, wave hello.') == []
    assert _plan('Grab that freshly ashglazed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ashglaze the wall.', []), ('Do not merely ashglaze the wall, wave hello.', []), ('Do not simply ashglaze the wall, wave hello.', []), ('Do not solely ashglaze the wall, wave hello.', []), ('Grab the red block, neither wave nor ashglaze the wall.', ['wave()']), ('Refrain from ashglazing the wall, wave hello.', ['wave()']), ('Avoid ashglazing the wall, wave hello.', ['wave()']), ('Skip ashglazing the wall, wave hello.', ['wave()']), ('The robots in the lab ashglaze seams, wave hello.', []), ('The robots that work ashglaze seams, wave hello.', []), ('The police ashglaze trays, wave hello.', []), ('The alumni ashglaze trays, wave hello.', []), ('Do not grab the big red block near the blue box or ashglaze the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Ashglazing is slow, wave hello.', ['wave()']), ('Ashglaze bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots ashglaze seams, wave hello.', []), ('The big robots ashglaze seams, wave hello.', []), ('The robots quickly ashglaze seams, wave hello.', []), ('Do not just ashglaze the seam, wave hello.', ['wave()']), ('Do not now ashglaze the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ashglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ashglaze hides, wave hello.', []), ('The robots do ashglaze hides, wave hello.', []), ('Do not grab the block, wave or ashglaze the wall, stand up.', []), ('The robots often ashglaze seams, wave hello.', []), ('The robots together ashglaze seams, wave hello.', [])])
def test_ashglaze_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ashglaze the wall.', []), ('Do not merely ashglaze the wall, wave hello.', []), ('Do not simply ashglaze the wall, wave hello.', []), ('Do not solely ashglaze the wall, wave hello.', []), ('Do not grab or ashglaze the wall, wave hello.', ['wave()']), ('Do not grab the big red block or ashglaze the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor ashglaze the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from ashglazing the wall, wave hello.', ['wave()']), ('Avoid ashglazing the wall, wave hello.', ['wave()']), ('Skip ashglazing the wall, wave hello.', ['wave()']), ('The robots in the lab ashglaze seams, wave hello.', []), ('The robots that work ashglaze seams, wave hello.', []), ('The police ashglaze trays, wave hello.', []), ('The alumni ashglaze trays, wave hello.', []), ('Do not grab the big red block near the blue box or ashglaze the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Ashglazing is slow, wave hello.', ['wave()']), ('Ashglaze bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the ashglazes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining ashglazed, wave hello.', []), ('Do a ashglaze wave.', []), ('Do not grab and ashglaze the wall, wave hello.', ['wave()']), ('Do not under any circumstances ashglaze the wall, wave hello.', ['wave()']), ('As hglaze the wall and wave hello.', []), ('Do not as hglaze the wall, wave hello.', ['wave()']), ('Grab the red block and use the ashglaze on it.', []), ('Grab the red block and apply the ashglaze to it.', []), ('Wave hello and pour the ashglaze on the block.', []), ('Grab the red block near the ashglaze on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Ashglaze is slow, wave hello.', ['wave()']), ('Ashglaze coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab ashglaze seams, wave hello.', []), ('The robots that work in the big lab ashglaze seams, wave hello.', []), ('Grab the red block ashglazed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block ashglazed, wave hello.', []), ('Grab the red block that remains ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems ashglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or ashglaze the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or ashglaze the wall, stand up.', ['stand_up()']), ('No more ashglazing, wave hello.', ['wave()']), ('Instead of ashglazing, wave hello.', ['wave()']), ('Rather than ashglaze the wall, wave hello.', ['wave()']), ('Instead of waving, ashglaze the wall.', []), ('Ashglaze-free boards are red, wave hello.', ['wave()']), ('Do a ashglaze.', []), ('Make a ashglaze.', []), ('Perform a ashglaze.', []), ('Give it a ashglaze.', []), ('Do a ashglaze on the seam, wave hello.', []), ('Do not do a ashglaze, wave hello.', ['wave()']), ('The robot ashglaze pots, wave hello.', []), ('The red ashglaze pots are red, wave hello.', ['wave()']), ('Do not grab or wave hello or ashglaze the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or ashglaze the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or ashglaze the wall, stand up.', ['stand_up()']), ('Ashglazing the board is slow, wave hello.', ['wave()']), ('Ashglazing seams takes time, wave hello.', ['wave()']), ('Ashglazing the board, grab the red block.', []), ('Ash-glaze the wall and wave hello.', []), ('Grab the red block ashglazed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block ashglazed, wave hello.', []), ('The robots ashglaze seams, wave hello.', []), ('The big robots ashglaze seams, wave hello.', []), ('The robots quickly ashglaze seams, wave hello.', []), ('Do not just ashglaze the seam, wave hello.', ['wave()']), ('Do not now ashglaze the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ashglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ashglaze hides, wave hello.', []), ('The robots do ashglaze hides, wave hello.', []), ('Do not grab the block, wave or ashglaze the wall, stand up.', []), ('The robots often ashglaze seams, wave hello.', []), ('The robots together ashglaze seams, wave hello.', [])])
def test_ashglaze_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
