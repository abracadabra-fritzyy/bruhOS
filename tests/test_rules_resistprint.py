"""Resistprint instruction must not plan the rest and report success.

No whitelist skill can resistprint, so planning the rest of the instruction
would seal a successful episode for resistprinting that never happened. The
planner must return no plan instead, while negated ("do not resistprint",
"without resistprinting", coordinated "do not grab or resistprint"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old resistprint bin", "my red resistprint bin", "the freshly resistprinted red block") --
and passive descriptions ("the red block that was resistprinted", "was just
resistprinted", "that got resistprinted", "that is getting resistprinted") plan exactly as
before, and stop still wins. "Do not only resistprint ..." stays an
instruction; "do not ever again resistprint ..." does not. The noun
exemption never covers a subject verb phrase ("The robot resistprints
the cloth", "The robot must resistprint the cloth"), while the demonstrative form
"Grab that freshly resistprinted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Resistprint the cloth and wave hello.', 'Resistprinting the cloth, grab the red block.', 'Grab the red block, then resistprint the cloth.', 'He resistprints the cloth, wave hello.', 'Never wave, resistprint the cloth and grab the red block.', 'Resistprint the cloth, then stand up.'])
def test_resistprint_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not resistprint the cloth, wave hello.', ['wave()']), ('Without resistprinting the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never resistprint the cloth, wave hello.', ['wave()']), ('Do not ever resistprint the cloth, wave hello.', ['wave()']), ('Cannot resistprint the cloth, wave hello.', ['wave()']), ("Shouldn't resistprint the cloth, wave hello.", ['wave()']), ('Do not quickly resistprint the cloth, wave hello.', ['wave()']), ('Grab the red block near the resistprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red resistprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly resistprinted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old resistprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red resistprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was resistprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly resistprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got resistprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets resistprinted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting resistprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or resistprint the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or resistprint the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_resistprint():
    assert _plan('Stop resistprinting the cloth.') == ['stop()']


def test_resistprint_review_controls():
    assert _plan('Do not only resistprint the cloth, wave hello.') == []
    assert _plan('Do not ever again resistprint the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now resistprinted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just resistprinted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot resistprints the cloth, wave hello.') == []
    assert _plan('The robot must resistprint the cloth, wave hello.') == []
    assert _plan('Grab that freshly resistprinted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or resistprint the wall.', []), ('Do not merely resistprint the wall, wave hello.', []), ('Do not simply resistprint the wall, wave hello.', []), ('Do not solely resistprint the wall, wave hello.', []), ('Grab the red block, neither wave nor resistprint the wall.', ['wave()']), ('Refrain from resistprinting the wall, wave hello.', ['wave()']), ('Avoid resistprinting the wall, wave hello.', ['wave()']), ('Skip resistprinting the wall, wave hello.', ['wave()']), ('The robots in the lab resistprint seams, wave hello.', []), ('The robots that work resistprint seams, wave hello.', []), ('The police resistprint trays, wave hello.', []), ('The alumni resistprint trays, wave hello.', []), ('Do not grab the big red block near the blue box or resistprint the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly resistprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently resistprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Resistprinting is slow, wave hello.', ['wave()']), ('Resistprint bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots resistprint seams, wave hello.', []), ('The big robots resistprint seams, wave hello.', []), ('The robots quickly resistprint seams, wave hello.', []), ('Do not just resistprint the seam, wave hello.', ['wave()']), ('Do not now resistprint the seam, wave hello.', ['wave()']), ('Grab the red block near the glass resistprint bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children resistprint hides, wave hello.', []), ('The robots do resistprint hides, wave hello.', []), ('Do not grab the block, wave or resistprint the wall, stand up.', []), ('The robots often resistprint seams, wave hello.', []), ('The robots together resistprint seams, wave hello.', []), ('Grab the red block near the resistprints.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining resistprinted, wave hello.', []), ('Do a resistprint wave.', []), ('Do not grab and resistprint the wall, wave hello.', ['wave()']), ('Do not under any circumstances resistprint the wall, wave hello.', ['wave()']), ('Re sistprint the wall and wave hello.', []), ('Do not re sistprint the wall, wave hello.', ['wave()']), ('Grab the red block and use the resistprint on it.', []), ('Grab the red block and apply the resistprint to it.', []), ('Wave hello and pour the resistprint on the block.', []), ('Grab the red block near the resistprint on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Resistprint is slow, wave hello.', ['wave()']), ('Resistprint coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab resistprint seams, wave hello.', []), ('The robots that work in the big lab resistprint seams, wave hello.', []), ('Grab the red block resistprinted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block resistprinted, wave hello.', []), ('Grab the red block that remains resistprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems resistprinted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or resistprint the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or resistprint the wall, stand up.', ['stand_up()']), ('No more resistprinting, wave hello.', ['wave()']), ('Instead of resistprinting, wave hello.', ['wave()']), ('Rather than resistprint the wall, wave hello.', ['wave()']), ('Instead of waving, resistprint the wall.', []), ('Resistprint-free boards are red, wave hello.', ['wave()']), ('Resistprinting the board is slow, wave hello.', ['wave()']), ('Resistprinting seams takes time, wave hello.', ['wave()']), ('Resistprinting the board, grab the red block.', []), ('Res-istprint the wall and wave hello.', []), ('Do a resistprint.', []), ('Make a resistprint.', []), ('Perform a resistprint.', []), ('Give it a resistprint.', []), ('Do a resistprint on the seam, wave hello.', []), ('Do a quick resistprint, wave hello.', []), ('Do not do a resistprint, wave hello.', ['wave()']), ('Never give it a resistprint, wave hello.', ['wave()']), ('Grab the resistprint bin.', ['walk_toward(target=box)', 'grab()']), ('Make a resistprint bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot resistprint pots, wave hello.', []), ('The robot resistprint cloth, wave hello.', []), ('The big robot resistprint pots, wave hello.', []), ('It resistprint pots, wave hello.', []), ('The red resistprint pots are red, wave hello.', ['wave()']), ('The resistprint pots are red, wave hello.', ['wave()']), ('The robot resistprint bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or resistprint the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or resistprint the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or resistprint the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or resistprint the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, resistprint the wall.', [])])
def test_resistprint_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
