"""Pietradura instruction must not plan the rest and report success.

No whitelist skill can pietradura, so planning the rest of the instruction
would seal a successful episode for pietraduraing that never happened. The
planner must return no plan instead, while negated ("do not pietradura",
"without pietraduraing", coordinated "do not grab or pietradura"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old pietradura bin", "my red pietradura bin", "the freshly pietraduraed red block") --
and passive descriptions ("the red block that was pietraduraed", "was just
pietraduraed", "that got pietraduraed", "that is getting pietraduraed") plan exactly as
before, and stop still wins. "Do not only pietradura ..." stays an
instruction; "do not ever again pietradura ..." does not. The noun
exemption never covers a subject verb phrase ("The robot pietraduras
the panel", "The robot must pietradura the panel"), while the demonstrative form
"Grab that freshly pietraduraed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Pietradura the panel and wave hello.', 'Pietraduraing the panel, grab the red block.', 'Grab the red block, then pietradura the panel.', 'He pietraduras the panel, wave hello.', 'Never wave, pietradura the panel and grab the red block.', 'Pietradura the panel, then stand up.'])
def test_pietradura_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not pietradura the panel, wave hello.', ['wave()']), ('Without pietraduraing the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never pietradura the panel, wave hello.', ['wave()']), ('Do not ever pietradura the panel, wave hello.', ['wave()']), ('Cannot pietradura the panel, wave hello.', ['wave()']), ("Shouldn't pietradura the panel, wave hello.", ['wave()']), ('Do not quickly pietradura the panel, wave hello.', ['wave()']), ('Grab the red block near the pietradura bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red pietradura bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly pietraduraed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old pietradura bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red pietradura bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was pietraduraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly pietraduraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got pietraduraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets pietraduraed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting pietraduraed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or pietradura the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or pietradura the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_pietradura():
    assert _plan('Stop pietraduraing the panel.') == ['stop()']


def test_pietradura_review_controls():
    assert _plan('Do not only pietradura the panel, wave hello.') == []
    assert _plan('Do not ever again pietradura the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now pietraduraed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just pietraduraed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot pietraduras the panel, wave hello.') == []
    assert _plan('The robot must pietradura the panel, wave hello.') == []
    assert _plan('Grab that freshly pietraduraed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or pietradura the wall.', []), ('Do not merely pietradura the wall, wave hello.', []), ('Do not simply pietradura the wall, wave hello.', []), ('Do not solely pietradura the wall, wave hello.', []), ('Grab the red block, neither wave nor pietradura the wall.', ['wave()']), ('Refrain from pietraduraing the wall, wave hello.', ['wave()']), ('Avoid pietraduraing the wall, wave hello.', ['wave()']), ('Skip pietraduraing the wall, wave hello.', ['wave()']), ('The robots in the lab pietradura seams, wave hello.', []), ('The robots that work pietradura seams, wave hello.', []), ('The police pietradura trays, wave hello.', []), ('The alumni pietradura trays, wave hello.', []), ('Do not grab the big red block near the blue box or pietradura the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly pietraduraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently pietraduraed.', ['walk_toward(target=red_block)', 'grab()']), ('Pietraduraing is slow, wave hello.', ['wave()']), ('Pietradura bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots pietradura seams, wave hello.', []), ('The big robots pietradura seams, wave hello.', []), ('The robots quickly pietradura seams, wave hello.', []), ('Do not just pietradura the seam, wave hello.', ['wave()']), ('Do not now pietradura the seam, wave hello.', ['wave()']), ('Grab the red block near the glass pietradura bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children pietradura hides, wave hello.', []), ('The robots do pietradura hides, wave hello.', []), ('Do not grab the block, wave or pietradura the wall, stand up.', []), ('The robots often pietradura seams, wave hello.', []), ('The robots together pietradura seams, wave hello.', []), ('Grab the red block near the pietraduras.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining pietraduraed, wave hello.', []), ('Do a pietradura wave.', []), ('Do not grab and pietradura the wall, wave hello.', ['wave()']), ('Do not under any circumstances pietradura the wall, wave hello.', ['wave()']), ('Pi etradura the wall and wave hello.', []), ('Do not pi etradura the wall, wave hello.', ['wave()']), ('Grab the red block and use the pietradura on it.', []), ('Grab the red block and apply the pietradura to it.', []), ('Wave hello and pour the pietradura on the block.', []), ('Grab the red block near the pietradura on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Pietradura is slow, wave hello.', ['wave()']), ('Pietradura coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab pietradura seams, wave hello.', []), ('The robots that work in the big lab pietradura seams, wave hello.', []), ('Grab the red block pietraduraed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block pietraduraed, wave hello.', []), ('Grab the red block that remains pietraduraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems pietraduraed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or pietradura the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or pietradura the wall, stand up.', ['stand_up()']), ('No more pietraduraing, wave hello.', ['wave()']), ('Instead of pietraduraing, wave hello.', ['wave()']), ('Rather than pietradura the wall, wave hello.', ['wave()']), ('Instead of waving, pietradura the wall.', []), ('Pietradura-free boards are red, wave hello.', ['wave()']), ('Pietraduraing the board is slow, wave hello.', ['wave()']), ('Pietraduraing seams takes time, wave hello.', ['wave()']), ('Pietraduraing the board, grab the red block.', []), ('Pie-tradura the wall and wave hello.', []), ('Do a pietradura.', []), ('Make a pietradura.', []), ('Perform a pietradura.', []), ('Give it a pietradura.', []), ('Do a pietradura on the seam, wave hello.', []), ('Do a quick pietradura, wave hello.', []), ('Do not do a pietradura, wave hello.', ['wave()']), ('Never give it a pietradura, wave hello.', ['wave()']), ('Grab the pietradura bin.', ['walk_toward(target=box)', 'grab()']), ('Make a pietradura bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot pietradura pots, wave hello.', []), ('The robot pietradura cloth, wave hello.', []), ('The big robot pietradura pots, wave hello.', []), ('It pietradura pots, wave hello.', []), ('The red pietradura pots are red, wave hello.', ['wave()']), ('The pietradura pots are red, wave hello.', ['wave()']), ('The robot pietradura bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or pietradura the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or pietradura the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or pietradura the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or pietradura the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, pietradura the wall.', [])])
def test_pietradura_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
