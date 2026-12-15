"""Marouflage instruction must not plan the rest and report success.

No whitelist skill can marouflage, so planning the rest of the instruction
would seal a successful episode for marouflageing that never happened. The
planner must return no plan instead, while negated ("do not marouflage",
"without marouflageing", coordinated "do not grab or marouflage"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old marouflage bin", "my red marouflage bin", "the freshly marouflageed red block") --
and passive descriptions ("the red block that was marouflageed", "was just
marouflageed", "that got marouflageed", "that is getting marouflageed") plan exactly as
before, and stop still wins. "Do not only marouflage ..." stays an
instruction; "do not ever again marouflage ..." does not. The noun
exemption never covers a subject verb phrase ("The robot marouflages
the canvas", "The robot must marouflage the canvas"), while the demonstrative form
"Grab that freshly marouflageed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Marouflage the canvas and wave hello.', 'Marouflageing the canvas, grab the red block.', 'Grab the red block, then marouflage the canvas.', 'He marouflages the canvas, wave hello.', 'Never wave, marouflage the canvas and grab the red block.', 'Marouflage the canvas, then stand up.'])
def test_marouflage_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not marouflage the canvas, wave hello.', ['wave()']), ('Without marouflageing the canvas, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never marouflage the canvas, wave hello.', ['wave()']), ('Do not ever marouflage the canvas, wave hello.', ['wave()']), ('Cannot marouflage the canvas, wave hello.', ['wave()']), ("Shouldn't marouflage the canvas, wave hello.", ['wave()']), ('Do not quickly marouflage the canvas, wave hello.', ['wave()']), ('Grab the red block near the marouflage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red marouflage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly marouflageed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old marouflage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red marouflage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was marouflageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly marouflageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got marouflageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets marouflageed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting marouflageed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or marouflage the canvas, stand up.', ['stand_up()']), ('Do not grab the big red block or marouflage the canvas, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_marouflage():
    assert _plan('Stop marouflageing the canvas.') == ['stop()']


def test_marouflage_review_controls():
    assert _plan('Do not only marouflage the canvas, wave hello.') == []
    assert _plan('Do not ever again marouflage the canvas, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now marouflageed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just marouflageed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot marouflages the canvas, wave hello.') == []
    assert _plan('The robot must marouflage the canvas, wave hello.') == []
    assert _plan('Grab that freshly marouflageed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or marouflage the wall.', []), ('Do not merely marouflage the wall, wave hello.', []), ('Do not simply marouflage the wall, wave hello.', []), ('Do not solely marouflage the wall, wave hello.', []), ('Grab the red block, neither wave nor marouflage the wall.', ['wave()']), ('Refrain from marouflageing the wall, wave hello.', ['wave()']), ('Avoid marouflageing the wall, wave hello.', ['wave()']), ('Skip marouflageing the wall, wave hello.', ['wave()']), ('The robots in the lab marouflage seams, wave hello.', []), ('The robots that work marouflage seams, wave hello.', []), ('The police marouflage trays, wave hello.', []), ('The alumni marouflage trays, wave hello.', []), ('Do not grab the big red block near the blue box or marouflage the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly marouflageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently marouflageed.', ['walk_toward(target=red_block)', 'grab()']), ('Marouflageing is slow, wave hello.', ['wave()']), ('Marouflage bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots marouflage seams, wave hello.', []), ('The big robots marouflage seams, wave hello.', []), ('The robots quickly marouflage seams, wave hello.', []), ('Do not just marouflage the seam, wave hello.', ['wave()']), ('Do not now marouflage the seam, wave hello.', ['wave()']), ('Grab the red block near the glass marouflage bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children marouflage hides, wave hello.', []), ('The robots do marouflage hides, wave hello.', []), ('Do not grab the block, wave or marouflage the wall, stand up.', []), ('The robots often marouflage seams, wave hello.', []), ('The robots together marouflage seams, wave hello.', []), ('Grab the red block near the marouflages.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining marouflageed, wave hello.', []), ('Do a marouflage wave.', []), ('Do not grab and marouflage the wall, wave hello.', ['wave()']), ('Do not under any circumstances marouflage the wall, wave hello.', ['wave()']), ('Ma rouflage the wall and wave hello.', []), ('Do not ma rouflage the wall, wave hello.', ['wave()']), ('Grab the red block and use the marouflage on it.', []), ('Grab the red block and apply the marouflage to it.', []), ('Wave hello and pour the marouflage on the block.', []), ('Grab the red block near the marouflage on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Marouflage is slow, wave hello.', ['wave()']), ('Marouflage coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab marouflage seams, wave hello.', []), ('The robots that work in the big lab marouflage seams, wave hello.', []), ('Grab the red block marouflageed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block marouflageed, wave hello.', []), ('Grab the red block that remains marouflageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems marouflageed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or marouflage the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or marouflage the wall, stand up.', ['stand_up()']), ('No more marouflageing, wave hello.', ['wave()']), ('Instead of marouflageing, wave hello.', ['wave()']), ('Rather than marouflage the wall, wave hello.', ['wave()']), ('Instead of waving, marouflage the wall.', []), ('Marouflage-free boards are red, wave hello.', ['wave()']), ('Marouflageing the board is slow, wave hello.', ['wave()']), ('Marouflageing seams takes time, wave hello.', ['wave()']), ('Marouflageing the board, grab the red block.', []), ('Mar-ouflage the wall and wave hello.', []), ('Do a marouflage.', []), ('Make a marouflage.', []), ('Perform a marouflage.', []), ('Give it a marouflage.', []), ('Do a marouflage on the seam, wave hello.', []), ('Do a quick marouflage, wave hello.', []), ('Do not do a marouflage, wave hello.', ['wave()']), ('Never give it a marouflage, wave hello.', ['wave()']), ('Grab the marouflage bin.', ['walk_toward(target=box)', 'grab()']), ('Make a marouflage bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot marouflage pots, wave hello.', []), ('The robot marouflage cloth, wave hello.', []), ('The big robot marouflage pots, wave hello.', []), ('It marouflage pots, wave hello.', []), ('The red marouflage pots are red, wave hello.', ['wave()']), ('The marouflage pots are red, wave hello.', ['wave()']), ('The robot marouflage bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or marouflage the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or marouflage the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or marouflage the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or marouflage the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, marouflage the wall.', [])])
def test_marouflage_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
