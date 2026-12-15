"""Spalt instruction must not plan the rest and report success.

No whitelist skill can spalt, so planning the rest of the instruction
would seal a successful episode for spalting that never happened. The
planner must return no plan instead, while negated ("do not spalt",
"without spalting", coordinated "do not grab or spalt"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old spalt bin", "my red spalt bin", "the freshly spalted red block") --
and passive descriptions ("the red block that was spalted", "was just
spalted", "that got spalted", "that is getting spalted") plan exactly as
before, and stop still wins. "Do not only spalt ..." stays an
instruction; "do not ever again spalt ..." does not. The noun
exemption never covers a subject verb phrase ("The robot spalts
the log", "The robot must spalt the log"), while the demonstrative form
"Grab that freshly spalted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Spalt the log and wave hello.', 'Spalting the log, grab the red block.', 'Grab the red block, then spalt the log.', 'He spalts the log, wave hello.', 'Never wave, spalt the log and grab the red block.', 'Spalt the log, then stand up.'])
def test_spalt_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not spalt the log, wave hello.', ['wave()']), ('Without spalting the log, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never spalt the log, wave hello.', ['wave()']), ('Do not ever spalt the log, wave hello.', ['wave()']), ('Cannot spalt the log, wave hello.', ['wave()']), ("Shouldn't spalt the log, wave hello.", ['wave()']), ('Do not quickly spalt the log, wave hello.', ['wave()']), ('Grab the red block near the spalt bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red spalt bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly spalted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old spalt bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red spalt bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was spalted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly spalted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got spalted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets spalted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting spalted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or spalt the log, stand up.', ['stand_up()']), ('Do not grab the big red block or spalt the log, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_spalt():
    assert _plan('Stop spalting the log.') == ['stop()']


def test_spalt_review_controls():
    assert _plan('Do not only spalt the log, wave hello.') == []
    assert _plan('Do not ever again spalt the log, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now spalted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just spalted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot spalts the log, wave hello.') == []
    assert _plan('The robot must spalt the log, wave hello.') == []
    assert _plan('Grab that freshly spalted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or spalt the wall.', []), ('Do not merely spalt the wall, wave hello.', []), ('Do not simply spalt the wall, wave hello.', []), ('Do not solely spalt the wall, wave hello.', []), ('Grab the red block, neither wave nor spalt the wall.', ['wave()']), ('Refrain from spalting the wall, wave hello.', ['wave()']), ('Avoid spalting the wall, wave hello.', ['wave()']), ('Skip spalting the wall, wave hello.', ['wave()']), ('The robots in the lab spalt seams, wave hello.', []), ('The robots that work spalt seams, wave hello.', []), ('The police spalt trays, wave hello.', []), ('The alumni spalt trays, wave hello.', []), ('Do not grab the big red block near the blue box or spalt the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly spalted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently spalted.', ['walk_toward(target=red_block)', 'grab()']), ('Spalting is slow, wave hello.', ['wave()']), ('Spalt bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots spalt seams, wave hello.', []), ('The big robots spalt seams, wave hello.', []), ('The robots quickly spalt seams, wave hello.', []), ('Do not just spalt the seam, wave hello.', ['wave()']), ('Do not now spalt the seam, wave hello.', ['wave()']), ('Grab the red block near the glass spalt bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children spalt hides, wave hello.', []), ('The robots do spalt hides, wave hello.', []), ('Do not grab the block, wave or spalt the wall, stand up.', []), ('The robots often spalt seams, wave hello.', []), ('The robots together spalt seams, wave hello.', []), ('Grab the red block near the spalts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining spalted, wave hello.', []), ('Do a spalt wave.', []), ('Do not grab and spalt the wall, wave hello.', ['wave()']), ('Do not under any circumstances spalt the wall, wave hello.', ['wave()']), ('Sp alt the wall and wave hello.', []), ('Do not sp alt the wall, wave hello.', ['wave()']), ('Grab the red block and use the spalt on it.', []), ('Grab the red block and apply the spalt to it.', []), ('Wave hello and pour the spalt on the block.', []), ('Grab the red block near the spalt on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Spalt is slow, wave hello.', ['wave()']), ('Spalt coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab spalt seams, wave hello.', []), ('The robots that work in the big lab spalt seams, wave hello.', []), ('Grab the red block spalted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block spalted, wave hello.', []), ('Grab the red block that remains spalted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems spalted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or spalt the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or spalt the wall, stand up.', ['stand_up()']), ('No more spalting, wave hello.', ['wave()']), ('Instead of spalting, wave hello.', ['wave()']), ('Rather than spalt the wall, wave hello.', ['wave()']), ('Instead of waving, spalt the wall.', []), ('Spalt-free boards are red, wave hello.', ['wave()']), ('Spalting the board is slow, wave hello.', ['wave()']), ('Spalting seams takes time, wave hello.', ['wave()']), ('Spalting the board, grab the red block.', []), ('Spa-lt the wall and wave hello.', [])])
def test_spalt_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
