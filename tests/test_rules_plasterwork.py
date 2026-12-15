"""Plasterwork instruction must not plan the rest and report success.

No whitelist skill can plasterwork, so planning the rest of the instruction
would seal a successful episode for plasterworking that never happened. The
planner must return no plan instead, while negated ("do not plasterwork",
"without plasterworking", coordinated "do not grab or plasterwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old plasterwork bin", "my red plasterwork bin", "the freshly plasterworked red block") --
and passive descriptions ("the red block that was plasterworked", "was just
plasterworked", "that got plasterworked", "that is getting plasterworked") plan exactly as
before, and stop still wins. "Do not only plasterwork ..." stays an
instruction; "do not ever again plasterwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot plasterworks
the ceiling", "The robot must plasterwork the ceiling"), while the demonstrative form
"Grab that freshly plasterworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Plasterwork the ceiling and wave hello.', 'Plasterworking the ceiling, grab the red block.', 'Grab the red block, then plasterwork the ceiling.', 'He plasterworks the ceiling, wave hello.', 'Never wave, plasterwork the ceiling and grab the red block.', 'Plasterwork the ceiling, then stand up.'])
def test_plasterwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not plasterwork the ceiling, wave hello.', ['wave()']), ('Without plasterworking the ceiling, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never plasterwork the ceiling, wave hello.', ['wave()']), ('Do not ever plasterwork the ceiling, wave hello.', ['wave()']), ('Cannot plasterwork the ceiling, wave hello.', ['wave()']), ("Shouldn't plasterwork the ceiling, wave hello.", ['wave()']), ('Do not quickly plasterwork the ceiling, wave hello.', ['wave()']), ('Grab the red block near the plasterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red plasterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly plasterworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old plasterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red plasterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was plasterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly plasterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got plasterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets plasterworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting plasterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or plasterwork the ceiling, stand up.', ['stand_up()']), ('Do not grab the big red block or plasterwork the ceiling, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_plasterwork():
    assert _plan('Stop plasterworking the ceiling.') == ['stop()']


def test_plasterwork_review_controls():
    assert _plan('Do not only plasterwork the ceiling, wave hello.') == []
    assert _plan('Do not ever again plasterwork the ceiling, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now plasterworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just plasterworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot plasterworks the ceiling, wave hello.') == []
    assert _plan('The robot must plasterwork the ceiling, wave hello.') == []
    assert _plan('Grab that freshly plasterworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or plasterwork the wall.', []), ('Do not merely plasterwork the wall, wave hello.', []), ('Do not simply plasterwork the wall, wave hello.', []), ('Do not solely plasterwork the wall, wave hello.', []), ('Grab the red block, neither wave nor plasterwork the wall.', ['wave()']), ('Refrain from plasterworking the wall, wave hello.', ['wave()']), ('Avoid plasterworking the wall, wave hello.', ['wave()']), ('Skip plasterworking the wall, wave hello.', ['wave()']), ('The robots in the lab plasterwork seams, wave hello.', []), ('The robots that work plasterwork seams, wave hello.', []), ('The police plasterwork trays, wave hello.', []), ('The alumni plasterwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or plasterwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly plasterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently plasterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Plasterworking is slow, wave hello.', ['wave()']), ('Plasterwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots plasterwork seams, wave hello.', []), ('The big robots plasterwork seams, wave hello.', []), ('The robots quickly plasterwork seams, wave hello.', []), ('Do not just plasterwork the seam, wave hello.', ['wave()']), ('Do not now plasterwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass plasterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children plasterwork hides, wave hello.', []), ('The robots do plasterwork hides, wave hello.', []), ('Do not grab the block, wave or plasterwork the wall, stand up.', []), ('The robots often plasterwork seams, wave hello.', []), ('The robots together plasterwork seams, wave hello.', []), ('Grab the red block near the plasterworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining plasterworked, wave hello.', []), ('Do a plasterwork wave.', []), ('Do not grab and plasterwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances plasterwork the wall, wave hello.', ['wave()']), ('Pl asterwork the wall and wave hello.', []), ('Do not pl asterwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the plasterwork on it.', []), ('Grab the red block and apply the plasterwork to it.', []), ('Wave hello and pour the plasterwork on the block.', []), ('Grab the red block near the plasterwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Plasterwork is slow, wave hello.', ['wave()']), ('Plasterwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab plasterwork seams, wave hello.', []), ('The robots that work in the big lab plasterwork seams, wave hello.', []), ('Grab the red block plasterworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block plasterworked, wave hello.', []), ('Grab the red block that remains plasterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems plasterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or plasterwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or plasterwork the wall, stand up.', ['stand_up()']), ('No more plasterworking, wave hello.', ['wave()']), ('Instead of plasterworking, wave hello.', ['wave()']), ('Rather than plasterwork the wall, wave hello.', ['wave()']), ('Instead of waving, plasterwork the wall.', []), ('Plasterwork-free boards are red, wave hello.', ['wave()']), ('Plasterworking the board is slow, wave hello.', ['wave()']), ('Plasterworking seams takes time, wave hello.', ['wave()']), ('Plasterworking the board, grab the red block.', []), ('Pla-sterwork the wall and wave hello.', []), ('Do a plasterwork.', []), ('Make a plasterwork.', []), ('Perform a plasterwork.', []), ('Give it a plasterwork.', []), ('Do a plasterwork on the seam, wave hello.', []), ('Do a quick plasterwork, wave hello.', []), ('Do not do a plasterwork, wave hello.', ['wave()']), ('Never give it a plasterwork, wave hello.', ['wave()']), ('Grab the plasterwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a plasterwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot plasterwork pots, wave hello.', []), ('The robot plasterwork cloth, wave hello.', []), ('The big robot plasterwork pots, wave hello.', []), ('It plasterwork pots, wave hello.', []), ('The red plasterwork pots are red, wave hello.', ['wave()']), ('The plasterwork pots are red, wave hello.', ['wave()']), ('The robot plasterwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or plasterwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or plasterwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or plasterwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or plasterwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, plasterwork the wall.', [])])
def test_plasterwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
