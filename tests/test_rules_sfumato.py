"""Sfumato instruction must not plan the rest and report success.

No whitelist skill can sfumato, so planning the rest of the instruction
would seal a successful episode for sfumatoing that never happened. The
planner must return no plan instead, while negated ("do not sfumato",
"without sfumatoing", coordinated "do not grab or sfumato"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old sfumato bin", "my red sfumato bin", "the freshly sfumatoed red block") --
and passive descriptions ("the red block that was sfumatoed", "was just
sfumatoed", "that got sfumatoed", "that is getting sfumatoed") plan exactly as
before, and stop still wins. "Do not only sfumato ..." stays an
instruction; "do not ever again sfumato ..." does not. The noun
exemption never covers a subject verb phrase ("The robot sfumatos
the canvas", "The robot must sfumato the canvas"), while the demonstrative form
"Grab that freshly sfumatoed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Sfumato the canvas and wave hello.', 'Sfumatoing the canvas, grab the red block.', 'Grab the red block, then sfumato the canvas.', 'He sfumatos the canvas, wave hello.', 'Never wave, sfumato the canvas and grab the red block.', 'Sfumato the canvas, then stand up.'])
def test_sfumato_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not sfumato the canvas, wave hello.', ['wave()']), ('Without sfumatoing the canvas, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never sfumato the canvas, wave hello.', ['wave()']), ('Do not ever sfumato the canvas, wave hello.', ['wave()']), ('Cannot sfumato the canvas, wave hello.', ['wave()']), ("Shouldn't sfumato the canvas, wave hello.", ['wave()']), ('Do not quickly sfumato the canvas, wave hello.', ['wave()']), ('Grab the red block near the sfumato bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red sfumato bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly sfumatoed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old sfumato bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red sfumato bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was sfumatoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly sfumatoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got sfumatoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets sfumatoed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting sfumatoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or sfumato the canvas, stand up.', ['stand_up()']), ('Do not grab the big red block or sfumato the canvas, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_sfumato():
    assert _plan('Stop sfumatoing the canvas.') == ['stop()']


def test_sfumato_review_controls():
    assert _plan('Do not only sfumato the canvas, wave hello.') == []
    assert _plan('Do not ever again sfumato the canvas, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now sfumatoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just sfumatoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot sfumatos the canvas, wave hello.') == []
    assert _plan('The robot must sfumato the canvas, wave hello.') == []
    assert _plan('Grab that freshly sfumatoed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or sfumato the wall.', []), ('Do not merely sfumato the wall, wave hello.', []), ('Do not simply sfumato the wall, wave hello.', []), ('Do not solely sfumato the wall, wave hello.', []), ('Grab the red block, neither wave nor sfumato the wall.', ['wave()']), ('Refrain from sfumatoing the wall, wave hello.', ['wave()']), ('Avoid sfumatoing the wall, wave hello.', ['wave()']), ('Skip sfumatoing the wall, wave hello.', ['wave()']), ('The robots in the lab sfumato seams, wave hello.', []), ('The robots that work sfumato seams, wave hello.', []), ('The police sfumato trays, wave hello.', []), ('The alumni sfumato trays, wave hello.', []), ('Do not grab the big red block near the blue box or sfumato the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly sfumatoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently sfumatoed.', ['walk_toward(target=red_block)', 'grab()']), ('Sfumatoing is slow, wave hello.', ['wave()']), ('Sfumato bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots sfumato seams, wave hello.', []), ('The big robots sfumato seams, wave hello.', []), ('The robots quickly sfumato seams, wave hello.', []), ('Do not just sfumato the seam, wave hello.', ['wave()']), ('Do not now sfumato the seam, wave hello.', ['wave()']), ('Grab the red block near the glass sfumato bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children sfumato hides, wave hello.', []), ('The robots do sfumato hides, wave hello.', []), ('Do not grab the block, wave or sfumato the wall, stand up.', []), ('The robots often sfumato seams, wave hello.', []), ('The robots together sfumato seams, wave hello.', []), ('Grab the red block near the sfumatos.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining sfumatoed, wave hello.', []), ('Do a sfumato wave.', []), ('Do not grab and sfumato the wall, wave hello.', ['wave()']), ('Do not under any circumstances sfumato the wall, wave hello.', ['wave()']), ('Sf umato the wall and wave hello.', []), ('Do not sf umato the wall, wave hello.', ['wave()']), ('Grab the red block and use the sfumato on it.', []), ('Grab the red block and apply the sfumato to it.', []), ('Wave hello and pour the sfumato on the block.', []), ('Grab the red block near the sfumato on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Sfumato is slow, wave hello.', ['wave()']), ('Sfumato coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab sfumato seams, wave hello.', []), ('The robots that work in the big lab sfumato seams, wave hello.', []), ('Grab the red block sfumatoed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block sfumatoed, wave hello.', []), ('Grab the red block that remains sfumatoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems sfumatoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or sfumato the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or sfumato the wall, stand up.', ['stand_up()']), ('No more sfumatoing, wave hello.', ['wave()']), ('Instead of sfumatoing, wave hello.', ['wave()']), ('Rather than sfumato the wall, wave hello.', ['wave()']), ('Instead of waving, sfumato the wall.', []), ('Sfumato-free boards are red, wave hello.', ['wave()']), ('Sfumatoing the board is slow, wave hello.', ['wave()']), ('Sfumatoing seams takes time, wave hello.', ['wave()']), ('Sfumatoing the board, grab the red block.', []), ('Sfu-mato the wall and wave hello.', []), ('Do a sfumato.', []), ('Make a sfumato.', []), ('Perform a sfumato.', []), ('Give it a sfumato.', []), ('Do a sfumato on the seam, wave hello.', []), ('Do a quick sfumato, wave hello.', []), ('Do not do a sfumato, wave hello.', ['wave()']), ('Never give it a sfumato, wave hello.', ['wave()']), ('Grab the sfumato bin.', ['walk_toward(target=box)', 'grab()']), ('Make a sfumato bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot sfumato pots, wave hello.', []), ('The robot sfumato cloth, wave hello.', []), ('The big robot sfumato pots, wave hello.', []), ('It sfumato pots, wave hello.', []), ('The red sfumato pots are red, wave hello.', ['wave()']), ('The sfumato pots are red, wave hello.', ['wave()']), ('The robot sfumato bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or sfumato the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or sfumato the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or sfumato the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or sfumato the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, sfumato the wall.', [])])
def test_sfumato_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
