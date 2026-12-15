"""Tenebrism instruction must not plan the rest and report success.

No whitelist skill can tenebrism, so planning the rest of the instruction
would seal a successful episode for tenebrisming that never happened. The
planner must return no plan instead, while negated ("do not tenebrism",
"without tenebrisming", coordinated "do not grab or tenebrism"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tenebrism bin", "my red tenebrism bin", "the freshly tenebrismed red block") --
and passive descriptions ("the red block that was tenebrismed", "was just
tenebrismed", "that got tenebrismed", "that is getting tenebrismed") plan exactly as
before, and stop still wins. "Do not only tenebrism ..." stays an
instruction; "do not ever again tenebrism ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tenebrisms
the canvas", "The robot must tenebrism the canvas"), while the demonstrative form
"Grab that freshly tenebrismed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tenebrism the canvas and wave hello.', 'Tenebrisming the canvas, grab the red block.', 'Grab the red block, then tenebrism the canvas.', 'He tenebrisms the canvas, wave hello.', 'Never wave, tenebrism the canvas and grab the red block.', 'Tenebrism the canvas, then stand up.'])
def test_tenebrism_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tenebrism the canvas, wave hello.', ['wave()']), ('Without tenebrisming the canvas, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tenebrism the canvas, wave hello.', ['wave()']), ('Do not ever tenebrism the canvas, wave hello.', ['wave()']), ('Cannot tenebrism the canvas, wave hello.', ['wave()']), ("Shouldn't tenebrism the canvas, wave hello.", ['wave()']), ('Do not quickly tenebrism the canvas, wave hello.', ['wave()']), ('Grab the red block near the tenebrism bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tenebrism bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly tenebrismed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tenebrism bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tenebrism bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was tenebrismed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly tenebrismed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got tenebrismed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets tenebrismed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting tenebrismed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tenebrism the canvas, stand up.', ['stand_up()']), ('Do not grab the big red block or tenebrism the canvas, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tenebrism():
    assert _plan('Stop tenebrisming the canvas.') == ['stop()']


def test_tenebrism_review_controls():
    assert _plan('Do not only tenebrism the canvas, wave hello.') == []
    assert _plan('Do not ever again tenebrism the canvas, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now tenebrismed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just tenebrismed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tenebrisms the canvas, wave hello.') == []
    assert _plan('The robot must tenebrism the canvas, wave hello.') == []
    assert _plan('Grab that freshly tenebrismed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tenebrism the wall.', []), ('Do not merely tenebrism the wall, wave hello.', []), ('Do not simply tenebrism the wall, wave hello.', []), ('Do not solely tenebrism the wall, wave hello.', []), ('Grab the red block, neither wave nor tenebrism the wall.', ['wave()']), ('Refrain from tenebrisming the wall, wave hello.', ['wave()']), ('Avoid tenebrisming the wall, wave hello.', ['wave()']), ('Skip tenebrisming the wall, wave hello.', ['wave()']), ('The robots in the lab tenebrism seams, wave hello.', []), ('The robots that work tenebrism seams, wave hello.', []), ('The police tenebrism trays, wave hello.', []), ('The alumni tenebrism trays, wave hello.', []), ('Do not grab the big red block near the blue box or tenebrism the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly tenebrismed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently tenebrismed.', ['walk_toward(target=red_block)', 'grab()']), ('Tenebrisming is slow, wave hello.', ['wave()']), ('Tenebrism bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tenebrism seams, wave hello.', []), ('The big robots tenebrism seams, wave hello.', []), ('The robots quickly tenebrism seams, wave hello.', []), ('Do not just tenebrism the seam, wave hello.', ['wave()']), ('Do not now tenebrism the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tenebrism bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tenebrism hides, wave hello.', []), ('The robots do tenebrism hides, wave hello.', []), ('Do not grab the block, wave or tenebrism the wall, stand up.', []), ('The robots often tenebrism seams, wave hello.', []), ('The robots together tenebrism seams, wave hello.', []), ('Grab the red block near the tenebrisms.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining tenebrismed, wave hello.', []), ('Do a tenebrism wave.', []), ('Do not grab and tenebrism the wall, wave hello.', ['wave()']), ('Do not under any circumstances tenebrism the wall, wave hello.', ['wave()']), ('Te nebrism the wall and wave hello.', []), ('Do not te nebrism the wall, wave hello.', ['wave()']), ('Grab the red block and use the tenebrism on it.', []), ('Grab the red block and apply the tenebrism to it.', []), ('Wave hello and pour the tenebrism on the block.', []), ('Grab the red block near the tenebrism on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Tenebrism is slow, wave hello.', ['wave()']), ('Tenebrism coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab tenebrism seams, wave hello.', []), ('The robots that work in the big lab tenebrism seams, wave hello.', []), ('Grab the red block tenebrismed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block tenebrismed, wave hello.', []), ('Grab the red block that remains tenebrismed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems tenebrismed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or tenebrism the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or tenebrism the wall, stand up.', ['stand_up()']), ('No more tenebrisming, wave hello.', ['wave()']), ('Instead of tenebrisming, wave hello.', ['wave()']), ('Rather than tenebrism the wall, wave hello.', ['wave()']), ('Instead of waving, tenebrism the wall.', []), ('Tenebrism-free boards are red, wave hello.', ['wave()']), ('Tenebrisming the board is slow, wave hello.', ['wave()']), ('Tenebrisming seams takes time, wave hello.', ['wave()']), ('Tenebrisming the board, grab the red block.', []), ('Ten-ebrism the wall and wave hello.', []), ('Do a tenebrism.', []), ('Make a tenebrism.', []), ('Perform a tenebrism.', []), ('Give it a tenebrism.', []), ('Do a tenebrism on the seam, wave hello.', []), ('Do a quick tenebrism, wave hello.', []), ('Do not do a tenebrism, wave hello.', ['wave()']), ('Never give it a tenebrism, wave hello.', ['wave()']), ('Grab the tenebrism bin.', ['walk_toward(target=box)', 'grab()']), ('Make a tenebrism bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot tenebrism pots, wave hello.', []), ('The robot tenebrism cloth, wave hello.', []), ('The big robot tenebrism pots, wave hello.', []), ('It tenebrism pots, wave hello.', []), ('The red tenebrism pots are red, wave hello.', ['wave()']), ('The tenebrism pots are red, wave hello.', ['wave()']), ('The robot tenebrism bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or tenebrism the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or tenebrism the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or tenebrism the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or tenebrism the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, tenebrism the wall.', [])])
def test_tenebrism_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
