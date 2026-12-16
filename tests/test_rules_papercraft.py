"""Papercraft instruction must not plan the rest and report success.

No whitelist skill can papercraft, so planning the rest of the instruction
would seal a successful episode for papercrafting that never happened. The
planner must return no plan instead, while negated ("do not papercraft",
"without papercrafting", coordinated "do not grab or papercraft"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old papercraft bin", "my red papercraft bin", "the freshly papercrafted red block") --
and passive descriptions ("the red block that was papercrafted", "was just
papercrafted", "that got papercrafted", "that is getting papercrafted") plan exactly as
before, and stop still wins. "Do not only papercraft ..." stays an
instruction; "do not ever again papercraft ..." does not. The noun
exemption never covers a subject verb phrase ("The robot papercrafts
the card", "The robot must papercraft the card"), while the demonstrative form
"Grab that freshly papercrafted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Papercraft the card and wave hello.', 'Papercrafting the card, grab the red block.', 'Grab the red block, then papercraft the card.', 'He papercrafts the card, wave hello.', 'Never wave, papercraft the card and grab the red block.', 'Papercraft the card, then stand up.'])
def test_papercraft_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not papercraft the card, wave hello.', ['wave()']), ('Without papercrafting the card, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never papercraft the card, wave hello.', ['wave()']), ('Do not ever papercraft the card, wave hello.', ['wave()']), ('Cannot papercraft the card, wave hello.', ['wave()']), ("Shouldn't papercraft the card, wave hello.", ['wave()']), ('Do not quickly papercraft the card, wave hello.', ['wave()']), ('Grab the red block near the papercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red papercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly papercrafted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old papercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red papercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was papercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly papercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got papercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets papercrafted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting papercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or papercraft the card, stand up.', ['stand_up()']), ('Do not grab the big red block or papercraft the card, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_papercraft():
    assert _plan('Stop papercrafting the card.') == ['stop()']


def test_papercraft_review_controls():
    assert _plan('Do not only papercraft the card, wave hello.') == []
    assert _plan('Do not ever again papercraft the card, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now papercrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just papercrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot papercrafts the card, wave hello.') == []
    assert _plan('The robot must papercraft the card, wave hello.') == []
    assert _plan('Grab that freshly papercrafted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or papercraft the wall.', []), ('Do not merely papercraft the wall, wave hello.', []), ('Do not simply papercraft the wall, wave hello.', []), ('Do not solely papercraft the wall, wave hello.', []), ('Grab the red block, neither wave nor papercraft the wall.', ['wave()']), ('Refrain from papercrafting the wall, wave hello.', ['wave()']), ('Avoid papercrafting the wall, wave hello.', ['wave()']), ('Skip papercrafting the wall, wave hello.', ['wave()']), ('The robots in the lab papercraft seams, wave hello.', []), ('The robots that work papercraft seams, wave hello.', []), ('The police papercraft trays, wave hello.', []), ('The alumni papercraft trays, wave hello.', []), ('Do not grab the big red block near the blue box or papercraft the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly papercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently papercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Papercrafting is slow, wave hello.', ['wave()']), ('Papercraft bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots papercraft seams, wave hello.', []), ('The big robots papercraft seams, wave hello.', []), ('The robots quickly papercraft seams, wave hello.', []), ('Do not just papercraft the seam, wave hello.', ['wave()']), ('Do not now papercraft the seam, wave hello.', ['wave()']), ('Grab the red block near the glass papercraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children papercraft hides, wave hello.', []), ('The robots do papercraft hides, wave hello.', []), ('Do not grab the block, wave or papercraft the wall, stand up.', []), ('The robots often papercraft seams, wave hello.', []), ('The robots together papercraft seams, wave hello.', []), ('Grab the red block near the papercrafts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining papercrafted, wave hello.', []), ('Do a papercraft wave.', []), ('Do not grab and papercraft the wall, wave hello.', ['wave()']), ('Do not under any circumstances papercraft the wall, wave hello.', ['wave()']), ('Pa percraft the wall and wave hello.', []), ('Do not pa percraft the wall, wave hello.', ['wave()']), ('Grab the red block and use the papercraft on it.', []), ('Grab the red block and apply the papercraft to it.', []), ('Wave hello and pour the papercraft on the block.', []), ('Grab the red block near the papercraft on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Papercraft is slow, wave hello.', ['wave()']), ('Papercraft coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab papercraft seams, wave hello.', []), ('The robots that work in the big lab papercraft seams, wave hello.', []), ('Grab the red block papercrafted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block papercrafted, wave hello.', []), ('Grab the red block that remains papercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems papercrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or papercraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or papercraft the wall, stand up.', ['stand_up()']), ('No more papercrafting, wave hello.', ['wave()']), ('Instead of papercrafting, wave hello.', ['wave()']), ('Rather than papercraft the wall, wave hello.', ['wave()']), ('Instead of waving, papercraft the wall.', []), ('Papercraft-free boards are red, wave hello.', ['wave()']), ('Papercrafting the board is slow, wave hello.', ['wave()']), ('Papercrafting seams takes time, wave hello.', ['wave()']), ('Papercrafting the board, grab the red block.', []), ('Pap-ercraft the wall and wave hello.', []), ('Do a papercraft.', []), ('Make a papercraft.', []), ('Perform a papercraft.', []), ('Give it a papercraft.', []), ('Do a papercraft on the seam, wave hello.', []), ('Do a quick papercraft, wave hello.', []), ('Do not do a papercraft, wave hello.', ['wave()']), ('Never give it a papercraft, wave hello.', ['wave()']), ('Grab the papercraft bin.', ['walk_toward(target=box)', 'grab()']), ('Make a papercraft bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot papercraft pots, wave hello.', []), ('The robot papercraft cloth, wave hello.', []), ('The big robot papercraft pots, wave hello.', []), ('It papercraft pots, wave hello.', []), ('The red papercraft pots are red, wave hello.', ['wave()']), ('The papercraft pots are red, wave hello.', ['wave()']), ('The robot papercraft bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or papercraft the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or papercraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or papercraft the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or papercraft the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, papercraft the wall.', [])])
def test_papercraft_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
