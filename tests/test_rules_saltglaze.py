"""Saltglaze instruction must not plan the rest and report success.

No whitelist skill can saltglaze, so planning the rest of the instruction
would seal a successful episode for saltglazing that never happened. The
planner must return no plan instead, while negated ("do not saltglaze",
"without saltglazing", coordinated "do not grab or saltglaze"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old saltglaze bin", "my red saltglaze bin", "the freshly saltglazed red block") --
and passive descriptions ("the red block that was saltglazed", "was just
saltglazed", "that got saltglazed", "that is getting saltglazed") plan exactly as
before, and stop still wins. "Do not only saltglaze ..." stays an
instruction; "do not ever again saltglaze ..." does not. The noun
exemption never covers a subject verb phrase ("The robot saltglazes
the pot", "The robot must saltglaze the pot"), while the demonstrative form
"Grab that freshly saltglazed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Saltglaze the pot and wave hello.', 'Saltglazing the pot, grab the red block.', 'Grab the red block, then saltglaze the pot.', 'He saltglazes the pot, wave hello.', 'Never wave, saltglaze the pot and grab the red block.', 'Saltglaze the pot, then stand up.'])
def test_saltglaze_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not saltglaze the pot, wave hello.', ['wave()']), ('Without saltglazing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never saltglaze the pot, wave hello.', ['wave()']), ('Do not ever saltglaze the pot, wave hello.', ['wave()']), ('Cannot saltglaze the pot, wave hello.', ['wave()']), ("Shouldn't saltglaze the pot, wave hello.", ['wave()']), ('Do not quickly saltglaze the pot, wave hello.', ['wave()']), ('Grab the red block near the saltglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red saltglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly saltglazed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old saltglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red saltglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets saltglazed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or saltglaze the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or saltglaze the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_saltglaze():
    assert _plan('Stop saltglazing the pot.') == ['stop()']


def test_saltglaze_review_controls():
    assert _plan('Do not only saltglaze the pot, wave hello.') == []
    assert _plan('Do not ever again saltglaze the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now saltglazed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just saltglazed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot saltglazes the pot, wave hello.') == []
    assert _plan('The robot must saltglaze the pot, wave hello.') == []
    assert _plan('Grab that freshly saltglazed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or saltglaze the wall.', []), ('Do not merely saltglaze the wall, wave hello.', []), ('Do not simply saltglaze the wall, wave hello.', []), ('Do not solely saltglaze the wall, wave hello.', []), ('Grab the red block, neither wave nor saltglaze the wall.', ['wave()']), ('Refrain from saltglazing the wall, wave hello.', ['wave()']), ('Avoid saltglazing the wall, wave hello.', ['wave()']), ('Skip saltglazing the wall, wave hello.', ['wave()']), ('The robots in the lab saltglaze seams, wave hello.', []), ('The robots that work saltglaze seams, wave hello.', []), ('The police saltglaze trays, wave hello.', []), ('The alumni saltglaze trays, wave hello.', []), ('Do not grab the big red block near the blue box or saltglaze the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Saltglazing is slow, wave hello.', ['wave()']), ('Saltglaze bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots saltglaze seams, wave hello.', []), ('The big robots saltglaze seams, wave hello.', []), ('The robots quickly saltglaze seams, wave hello.', []), ('Do not just saltglaze the seam, wave hello.', ['wave()']), ('Do not now saltglaze the seam, wave hello.', ['wave()']), ('Grab the red block near the glass saltglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children saltglaze hides, wave hello.', []), ('The robots do saltglaze hides, wave hello.', []), ('Do not grab the block, wave or saltglaze the wall, stand up.', []), ('The robots often saltglaze seams, wave hello.', []), ('The robots together saltglaze seams, wave hello.', [])])
def test_saltglaze_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or saltglaze the wall.', []), ('Do not merely saltglaze the wall, wave hello.', []), ('Do not simply saltglaze the wall, wave hello.', []), ('Do not solely saltglaze the wall, wave hello.', []), ('Do not grab or saltglaze the wall, wave hello.', ['wave()']), ('Do not grab the big red block or saltglaze the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor saltglaze the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from saltglazing the wall, wave hello.', ['wave()']), ('Avoid saltglazing the wall, wave hello.', ['wave()']), ('Skip saltglazing the wall, wave hello.', ['wave()']), ('The robots in the lab saltglaze seams, wave hello.', []), ('The robots that work saltglaze seams, wave hello.', []), ('The police saltglaze trays, wave hello.', []), ('The alumni saltglaze trays, wave hello.', []), ('Do not grab the big red block near the blue box or saltglaze the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Saltglazing is slow, wave hello.', ['wave()']), ('Saltglaze bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the saltglazes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining saltglazed, wave hello.', []), ('Do a saltglaze wave.', []), ('Do not grab and saltglaze the wall, wave hello.', ['wave()']), ('Do not under any circumstances saltglaze the wall, wave hello.', ['wave()']), ('Sa ltglaze the wall and wave hello.', []), ('Do not sa ltglaze the wall, wave hello.', ['wave()']), ('Grab the red block and use the saltglaze on it.', []), ('Grab the red block and apply the saltglaze to it.', []), ('Wave hello and pour the saltglaze on the block.', []), ('Grab the red block near the saltglaze on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Saltglaze is slow, wave hello.', ['wave()']), ('Saltglaze coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab saltglaze seams, wave hello.', []), ('The robots that work in the big lab saltglaze seams, wave hello.', []), ('Grab the red block saltglazed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block saltglazed, wave hello.', []), ('Grab the red block that remains saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems saltglazed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or saltglaze the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or saltglaze the wall, stand up.', ['stand_up()']), ('No more saltglazing, wave hello.', ['wave()']), ('Instead of saltglazing, wave hello.', ['wave()']), ('Rather than saltglaze the wall, wave hello.', ['wave()']), ('Instead of waving, saltglaze the wall.', []), ('Saltglaze-free boards are red, wave hello.', ['wave()']), ('Do a saltglaze.', []), ('Make a saltglaze.', []), ('Perform a saltglaze.', []), ('Give it a saltglaze.', []), ('Do a saltglaze on the seam, wave hello.', []), ('Do not do a saltglaze, wave hello.', ['wave()']), ('The robot saltglaze pots, wave hello.', []), ('The red saltglaze pots are red, wave hello.', ['wave()']), ('Do not grab or wave hello or saltglaze the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or saltglaze the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or saltglaze the wall, stand up.', ['stand_up()']), ('Saltglazing the board is slow, wave hello.', ['wave()']), ('Saltglazing seams takes time, wave hello.', ['wave()']), ('Saltglazing the board, grab the red block.', []), ('Sal-tglaze the wall and wave hello.', []), ('Grab the red block saltglazed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block saltglazed, wave hello.', []), ('The robots saltglaze seams, wave hello.', []), ('The big robots saltglaze seams, wave hello.', []), ('The robots quickly saltglaze seams, wave hello.', []), ('Do not just saltglaze the seam, wave hello.', ['wave()']), ('Do not now saltglaze the seam, wave hello.', ['wave()']), ('Grab the red block near the glass saltglaze bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children saltglaze hides, wave hello.', []), ('The robots do saltglaze hides, wave hello.', []), ('Do not grab the block, wave or saltglaze the wall, stand up.', []), ('The robots often saltglaze seams, wave hello.', []), ('The robots together saltglaze seams, wave hello.', [])])
def test_saltglaze_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
