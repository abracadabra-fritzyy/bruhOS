"""Reliefprint instruction must not plan the rest and report success.

No whitelist skill can reliefprint, so planning the rest of the instruction
would seal a successful episode for reliefprinting that never happened. The
planner must return no plan instead, while negated ("do not reliefprint",
"without reliefprinting", coordinated "do not grab or reliefprint"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old reliefprint bin", "my red reliefprint bin", "the freshly reliefprinted red block") --
and passive descriptions ("the red block that was reliefprinted", "was just
reliefprinted", "that got reliefprinted", "that is getting reliefprinted") plan exactly as
before, and stop still wins. "Do not only reliefprint ..." stays an
instruction; "do not ever again reliefprint ..." does not. The noun
exemption never covers a subject verb phrase ("The robot reliefprints
the print", "The robot must reliefprint the print"), while the demonstrative form
"Grab that freshly reliefprinted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Reliefprint the print and wave hello.', 'Reliefprinting the print, grab the red block.', 'Grab the red block, then reliefprint the print.', 'He reliefprints the print, wave hello.', 'Never wave, reliefprint the print and grab the red block.', 'Reliefprint the print, then stand up.'])
def test_reliefprint_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not reliefprint the print, wave hello.', ['wave()']), ('Without reliefprinting the print, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never reliefprint the print, wave hello.', ['wave()']), ('Do not ever reliefprint the print, wave hello.', ['wave()']), ('Cannot reliefprint the print, wave hello.', ['wave()']), ("Shouldn't reliefprint the print, wave hello.", ['wave()']), ('Do not quickly reliefprint the print, wave hello.', ['wave()']), ('Grab the red block near the reliefprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red reliefprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly reliefprinted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old reliefprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red reliefprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was reliefprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly reliefprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got reliefprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets reliefprinted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting reliefprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or reliefprint the print, stand up.', ['stand_up()']), ('Do not grab the big red block or reliefprint the print, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_reliefprint():
    assert _plan('Stop reliefprinting the print.') == ['stop()']


def test_reliefprint_review_controls():
    assert _plan('Do not only reliefprint the print, wave hello.') == []
    assert _plan('Do not ever again reliefprint the print, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now reliefprinted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just reliefprinted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot reliefprints the print, wave hello.') == []
    assert _plan('The robot must reliefprint the print, wave hello.') == []
    assert _plan('Grab that freshly reliefprinted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or reliefprint the wall.', []), ('Do not merely reliefprint the wall, wave hello.', []), ('Do not simply reliefprint the wall, wave hello.', []), ('Do not solely reliefprint the wall, wave hello.', []), ('Grab the red block, neither wave nor reliefprint the wall.', ['wave()']), ('Refrain from reliefprinting the wall, wave hello.', ['wave()']), ('Avoid reliefprinting the wall, wave hello.', ['wave()']), ('Skip reliefprinting the wall, wave hello.', ['wave()']), ('The robots in the lab reliefprint seams, wave hello.', []), ('The robots that work reliefprint seams, wave hello.', []), ('The police reliefprint trays, wave hello.', []), ('The alumni reliefprint trays, wave hello.', []), ('Do not grab the big red block near the blue box or reliefprint the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly reliefprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently reliefprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Reliefprinting is slow, wave hello.', ['wave()']), ('Reliefprint bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots reliefprint seams, wave hello.', []), ('The big robots reliefprint seams, wave hello.', []), ('The robots quickly reliefprint seams, wave hello.', []), ('Do not just reliefprint the seam, wave hello.', ['wave()']), ('Do not now reliefprint the seam, wave hello.', ['wave()']), ('Grab the red block near the glass reliefprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children reliefprint hides, wave hello.', []), ('The robots do reliefprint hides, wave hello.', []), ('Do not grab the block, wave or reliefprint the wall, stand up.', []), ('The robots often reliefprint seams, wave hello.', []), ('The robots together reliefprint seams, wave hello.', []), ('Grab the red block near the reliefprints.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining reliefprinted, wave hello.', []), ('Do a reliefprint wave.', []), ('Do not grab and reliefprint the wall, wave hello.', ['wave()']), ('Do not under any circumstances reliefprint the wall, wave hello.', ['wave()']), ('Re liefprint the wall and wave hello.', []), ('Do not re liefprint the wall, wave hello.', ['wave()']), ('Grab the red block and use the reliefprint on it.', []), ('Grab the red block and apply the reliefprint to it.', []), ('Wave hello and pour the reliefprint on the block.', []), ('Grab the red block near the reliefprint on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Reliefprint is slow, wave hello.', ['wave()']), ('Reliefprint coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab reliefprint seams, wave hello.', []), ('The robots that work in the big lab reliefprint seams, wave hello.', []), ('Grab the red block reliefprinted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block reliefprinted, wave hello.', []), ('Grab the red block that remains reliefprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems reliefprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or reliefprint the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or reliefprint the wall, stand up.', ['stand_up()']), ('No more reliefprinting, wave hello.', ['wave()']), ('Instead of reliefprinting, wave hello.', ['wave()']), ('Rather than reliefprint the wall, wave hello.', ['wave()']), ('Instead of waving, reliefprint the wall.', []), ('Reliefprint-free boards are red, wave hello.', ['wave()']), ('Reliefprinting the board is slow, wave hello.', ['wave()']), ('Reliefprinting seams takes time, wave hello.', ['wave()']), ('Reliefprinting the board, grab the red block.', []), ('Rel-iefprint the wall and wave hello.', []), ('Do a reliefprint.', []), ('Make a reliefprint.', []), ('Perform a reliefprint.', []), ('Give it a reliefprint.', []), ('Do a reliefprint on the seam, wave hello.', []), ('Do a quick reliefprint, wave hello.', []), ('Do not do a reliefprint, wave hello.', ['wave()']), ('Never give it a reliefprint, wave hello.', ['wave()']), ('Grab the reliefprint bin.', ['walk_toward(target=box)', 'grab()']), ('Make a reliefprint bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot reliefprint pots, wave hello.', []), ('The robot reliefprint cloth, wave hello.', []), ('The big robot reliefprint pots, wave hello.', []), ('It reliefprint pots, wave hello.', []), ('The red reliefprint pots are red, wave hello.', ['wave()']), ('The reliefprint pots are red, wave hello.', ['wave()']), ('The robot reliefprint bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or reliefprint the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or reliefprint the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or reliefprint the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or reliefprint the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, reliefprint the wall.', [])])
def test_reliefprint_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
