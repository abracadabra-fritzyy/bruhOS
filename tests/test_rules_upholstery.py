"""Upholstery instruction must not plan the rest and report success.

No whitelist skill can upholstery, so planning the rest of the instruction
would seal a successful episode for upholsterying that never happened. The
planner must return no plan instead, while negated ("do not upholstery",
"without upholsterying", coordinated "do not grab or upholstery"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old upholstery bin", "my red upholstery bin", "the freshly upholsteryed red block") --
and passive descriptions ("the red block that was upholsteryed", "was just
upholsteryed", "that got upholsteryed", "that is getting upholsteryed") plan exactly as
before, and stop still wins. "Do not only upholstery ..." stays an
instruction; "do not ever again upholstery ..." does not. The noun
exemption never covers a subject verb phrase ("The robot upholsterys
the chair", "The robot must upholstery the chair"), while the demonstrative form
"Grab that freshly upholsteryed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Upholstery the chair and wave hello.', 'Upholsterying the chair, grab the red block.', 'Grab the red block, then upholstery the chair.', 'He upholsterys the chair, wave hello.', 'Never wave, upholstery the chair and grab the red block.', 'Upholstery the chair, then stand up.'])
def test_upholstery_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not upholstery the chair, wave hello.', ['wave()']), ('Without upholsterying the chair, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never upholstery the chair, wave hello.', ['wave()']), ('Do not ever upholstery the chair, wave hello.', ['wave()']), ('Cannot upholstery the chair, wave hello.', ['wave()']), ("Shouldn't upholstery the chair, wave hello.", ['wave()']), ('Do not quickly upholstery the chair, wave hello.', ['wave()']), ('Grab the red block near the upholstery bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red upholstery bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly upholsteryed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old upholstery bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red upholstery bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was upholsteryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly upholsteryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got upholsteryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets upholsteryed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting upholsteryed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or upholstery the chair, stand up.', ['stand_up()']), ('Do not grab the big red block or upholstery the chair, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_upholstery():
    assert _plan('Stop upholsterying the chair.') == ['stop()']


def test_upholstery_review_controls():
    assert _plan('Do not only upholstery the chair, wave hello.') == []
    assert _plan('Do not ever again upholstery the chair, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now upholsteryed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just upholsteryed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot upholsterys the chair, wave hello.') == []
    assert _plan('The robot must upholstery the chair, wave hello.') == []
    assert _plan('Grab that freshly upholsteryed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or upholstery the wall.', []), ('Do not merely upholstery the wall, wave hello.', []), ('Do not simply upholstery the wall, wave hello.', []), ('Do not solely upholstery the wall, wave hello.', []), ('Grab the red block, neither wave nor upholstery the wall.', ['wave()']), ('Refrain from upholsterying the wall, wave hello.', ['wave()']), ('Avoid upholsterying the wall, wave hello.', ['wave()']), ('Skip upholsterying the wall, wave hello.', ['wave()']), ('The robots in the lab upholstery seams, wave hello.', []), ('The robots that work upholstery seams, wave hello.', []), ('The police upholstery trays, wave hello.', []), ('The alumni upholstery trays, wave hello.', []), ('Do not grab the big red block near the blue box or upholstery the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly upholsteryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently upholsteryed.', ['walk_toward(target=red_block)', 'grab()']), ('Upholsterying is slow, wave hello.', ['wave()']), ('Upholstery bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots upholstery seams, wave hello.', []), ('The big robots upholstery seams, wave hello.', []), ('The robots quickly upholstery seams, wave hello.', []), ('Do not just upholstery the seam, wave hello.', ['wave()']), ('Do not now upholstery the seam, wave hello.', ['wave()']), ('Grab the red block near the glass upholstery bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children upholstery hides, wave hello.', []), ('The robots do upholstery hides, wave hello.', []), ('Do not grab the block, wave or upholstery the wall, stand up.', []), ('The robots often upholstery seams, wave hello.', []), ('The robots together upholstery seams, wave hello.', []), ('Grab the red block near the upholsterys.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining upholsteryed, wave hello.', []), ('Do a upholstery wave.', []), ('Do not grab and upholstery the wall, wave hello.', ['wave()']), ('Do not under any circumstances upholstery the wall, wave hello.', ['wave()']), ('Up holstery the wall and wave hello.', []), ('Do not up holstery the wall, wave hello.', ['wave()']), ('Grab the red block and use the upholstery on it.', []), ('Grab the red block and apply the upholstery to it.', []), ('Wave hello and pour the upholstery on the block.', []), ('Grab the red block near the upholstery on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Upholstery is slow, wave hello.', ['wave()']), ('Upholstery coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab upholstery seams, wave hello.', []), ('The robots that work in the big lab upholstery seams, wave hello.', []), ('Grab the red block upholsteryed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block upholsteryed, wave hello.', []), ('Grab the red block that remains upholsteryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems upholsteryed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or upholstery the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or upholstery the wall, stand up.', ['stand_up()']), ('No more upholsterying, wave hello.', ['wave()']), ('Instead of upholsterying, wave hello.', ['wave()']), ('Rather than upholstery the wall, wave hello.', ['wave()']), ('Instead of waving, upholstery the wall.', []), ('Upholstery-free boards are red, wave hello.', ['wave()']), ('Upholsterying the board is slow, wave hello.', ['wave()']), ('Upholsterying seams takes time, wave hello.', ['wave()']), ('Upholsterying the board, grab the red block.', []), ('Uph-olstery the wall and wave hello.', []), ('Do a upholstery.', []), ('Make a upholstery.', []), ('Perform a upholstery.', []), ('Give it a upholstery.', []), ('Do a upholstery on the seam, wave hello.', []), ('Do a quick upholstery, wave hello.', []), ('Do not do a upholstery, wave hello.', ['wave()']), ('Never give it a upholstery, wave hello.', ['wave()']), ('Grab the upholstery bin.', ['walk_toward(target=box)', 'grab()']), ('Make a upholstery bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot upholstery pots, wave hello.', []), ('The robot upholstery cloth, wave hello.', []), ('The big robot upholstery pots, wave hello.', []), ('It upholstery pots, wave hello.', []), ('The red upholstery pots are red, wave hello.', ['wave()']), ('The upholstery pots are red, wave hello.', ['wave()']), ('The robot upholstery bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or upholstery the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or upholstery the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or upholstery the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or upholstery the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, upholstery the wall.', [])])
def test_upholstery_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
