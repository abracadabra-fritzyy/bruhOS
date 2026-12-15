"""Ebru instruction must not plan the rest and report success.

No whitelist skill can ebru, so planning the rest of the instruction
would seal a successful episode for ebruing that never happened. The
planner must return no plan instead, while negated ("do not ebru",
"without ebruing", coordinated "do not grab or ebru"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old ebru bin", "my red ebru bin", "the freshly ebrued red block") --
and passive descriptions ("the red block that was ebrued", "was just
ebrued", "that got ebrued", "that is getting ebrued") plan exactly as
before, and stop still wins. "Do not only ebru ..." stays an
instruction; "do not ever again ebru ..." does not. The noun
exemption never covers a subject verb phrase ("The robot ebrus
the sheet", "The robot must ebru the sheet"), while the demonstrative form
"Grab that freshly ebrued red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Ebru the sheet and wave hello.', 'Ebruing the sheet, grab the red block.', 'Grab the red block, then ebru the sheet.', 'He ebrus the sheet, wave hello.', 'Never wave, ebru the sheet and grab the red block.', 'Ebru the sheet, then stand up.'])
def test_ebru_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ebru the sheet, wave hello.', ['wave()']), ('Without ebruing the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never ebru the sheet, wave hello.', ['wave()']), ('Do not ever ebru the sheet, wave hello.', ['wave()']), ('Cannot ebru the sheet, wave hello.', ['wave()']), ("Shouldn't ebru the sheet, wave hello.", ['wave()']), ('Do not quickly ebru the sheet, wave hello.', ['wave()']), ('Grab the red block near the ebru bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red ebru bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly ebrued red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old ebru bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red ebru bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was ebrued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly ebrued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got ebrued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets ebrued every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting ebrued.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or ebru the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or ebru the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_ebru():
    assert _plan('Stop ebruing the sheet.') == ['stop()']


def test_ebru_review_controls():
    assert _plan('Do not only ebru the sheet, wave hello.') == []
    assert _plan('Do not ever again ebru the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now ebrued.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just ebrued.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot ebrus the sheet, wave hello.') == []
    assert _plan('The robot must ebru the sheet, wave hello.') == []
    assert _plan('Grab that freshly ebrued red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ebru the wall.', []), ('Do not merely ebru the wall, wave hello.', []), ('Do not simply ebru the wall, wave hello.', []), ('Do not solely ebru the wall, wave hello.', []), ('Grab the red block, neither wave nor ebru the wall.', ['wave()']), ('Refrain from ebruing the wall, wave hello.', ['wave()']), ('Avoid ebruing the wall, wave hello.', ['wave()']), ('Skip ebruing the wall, wave hello.', ['wave()']), ('The robots in the lab ebru seams, wave hello.', []), ('The robots that work ebru seams, wave hello.', []), ('The police ebru trays, wave hello.', []), ('The alumni ebru trays, wave hello.', []), ('Do not grab the big red block near the blue box or ebru the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly ebrued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently ebrued.', ['walk_toward(target=red_block)', 'grab()']), ('Ebruing is slow, wave hello.', ['wave()']), ('Ebru bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots ebru seams, wave hello.', []), ('The big robots ebru seams, wave hello.', []), ('The robots quickly ebru seams, wave hello.', []), ('Do not just ebru the seam, wave hello.', ['wave()']), ('Do not now ebru the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ebru bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ebru hides, wave hello.', []), ('The robots do ebru hides, wave hello.', []), ('Do not grab the block, wave or ebru the wall, stand up.', []), ('The robots often ebru seams, wave hello.', []), ('The robots together ebru seams, wave hello.', []), ('Grab the red block near the ebrus.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining ebrued, wave hello.', []), ('Do a ebru wave.', []), ('Do not grab and ebru the wall, wave hello.', ['wave()']), ('Do not under any circumstances ebru the wall, wave hello.', ['wave()']), ('Eb ru the wall and wave hello.', []), ('Do not eb ru the wall, wave hello.', ['wave()']), ('Grab the red block and use the ebru on it.', []), ('Grab the red block and apply the ebru to it.', []), ('Wave hello and pour the ebru on the block.', []), ('Grab the red block near the ebru on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Ebru is slow, wave hello.', ['wave()']), ('Ebru coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab ebru seams, wave hello.', []), ('The robots that work in the big lab ebru seams, wave hello.', []), ('Grab the red block ebrued yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block ebrued, wave hello.', []), ('Grab the red block that remains ebrued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems ebrued.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or ebru the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or ebru the wall, stand up.', ['stand_up()']), ('No more ebruing, wave hello.', ['wave()']), ('Instead of ebruing, wave hello.', ['wave()']), ('Rather than ebru the wall, wave hello.', ['wave()']), ('Instead of waving, ebru the wall.', []), ('Ebru-free boards are red, wave hello.', ['wave()']), ('Ebruing the board is slow, wave hello.', ['wave()']), ('Ebruing seams takes time, wave hello.', ['wave()']), ('Ebruing the board, grab the red block.', []), ('Ebr-u the wall and wave hello.', []), ('Do a ebru.', []), ('Make a ebru.', []), ('Perform a ebru.', []), ('Give it a ebru.', []), ('Do a ebru on the seam, wave hello.', []), ('Do a quick ebru, wave hello.', []), ('Do not do a ebru, wave hello.', ['wave()']), ('Never give it a ebru, wave hello.', ['wave()']), ('Grab the ebru bin.', ['walk_toward(target=box)', 'grab()']), ('Make a ebru bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot ebru pots, wave hello.', []), ('The robot ebru cloth, wave hello.', []), ('The big robot ebru pots, wave hello.', []), ('It ebru pots, wave hello.', []), ('The red ebru pots are red, wave hello.', ['wave()']), ('The ebru pots are red, wave hello.', ['wave()']), ('The robot ebru bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or ebru the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or ebru the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or ebru the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or ebru the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, ebru the wall.', [])])
def test_ebru_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
