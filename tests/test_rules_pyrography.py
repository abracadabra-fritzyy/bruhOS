"""Pyrography instruction must not plan the rest and report success.

No whitelist skill can pyrography, so planning the rest of the instruction
would seal a successful episode for pyrographying that never happened. The
planner must return no plan instead, while negated ("do not pyrography",
"without pyrographying", coordinated "do not grab or pyrography"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old pyrography bin", "my red pyrography bin", "the freshly pyrographyed red block") --
and passive descriptions ("the red block that was pyrographyed", "was just
pyrographyed", "that got pyrographyed", "that is getting pyrographyed") plan exactly as
before, and stop still wins. "Do not only pyrography ..." stays an
instruction; "do not ever again pyrography ..." does not. The noun
exemption never covers a subject verb phrase ("The robot pyrographys
the panel", "The robot must pyrography the panel"), while the demonstrative form
"Grab that freshly pyrographyed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Pyrography the panel and wave hello.', 'Pyrographying the panel, grab the red block.', 'Grab the red block, then pyrography the panel.', 'He pyrographys the panel, wave hello.', 'Never wave, pyrography the panel and grab the red block.', 'Pyrography the panel, then stand up.'])
def test_pyrography_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not pyrography the panel, wave hello.', ['wave()']), ('Without pyrographying the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never pyrography the panel, wave hello.', ['wave()']), ('Do not ever pyrography the panel, wave hello.', ['wave()']), ('Cannot pyrography the panel, wave hello.', ['wave()']), ("Shouldn't pyrography the panel, wave hello.", ['wave()']), ('Do not quickly pyrography the panel, wave hello.', ['wave()']), ('Grab the red block near the pyrography bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red pyrography bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly pyrographyed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old pyrography bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red pyrography bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was pyrographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly pyrographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got pyrographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets pyrographyed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting pyrographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or pyrography the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or pyrography the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_pyrography():
    assert _plan('Stop pyrographying the panel.') == ['stop()']


def test_pyrography_review_controls():
    assert _plan('Do not only pyrography the panel, wave hello.') == []
    assert _plan('Do not ever again pyrography the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now pyrographyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just pyrographyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot pyrographys the panel, wave hello.') == []
    assert _plan('The robot must pyrography the panel, wave hello.') == []
    assert _plan('Grab that freshly pyrographyed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or pyrography the wall.', []), ('Do not merely pyrography the wall, wave hello.', []), ('Do not simply pyrography the wall, wave hello.', []), ('Do not solely pyrography the wall, wave hello.', []), ('Grab the red block, neither wave nor pyrography the wall.', ['wave()']), ('Refrain from pyrographying the wall, wave hello.', ['wave()']), ('Avoid pyrographying the wall, wave hello.', ['wave()']), ('Skip pyrographying the wall, wave hello.', ['wave()']), ('The robots in the lab pyrography seams, wave hello.', []), ('The robots that work pyrography seams, wave hello.', []), ('The police pyrography trays, wave hello.', []), ('The alumni pyrography trays, wave hello.', []), ('Do not grab the big red block near the blue box or pyrography the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly pyrographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently pyrographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Pyrographying is slow, wave hello.', ['wave()']), ('Pyrography bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots pyrography seams, wave hello.', []), ('The big robots pyrography seams, wave hello.', []), ('The robots quickly pyrography seams, wave hello.', []), ('Do not just pyrography the seam, wave hello.', ['wave()']), ('Do not now pyrography the seam, wave hello.', ['wave()']), ('Grab the red block near the glass pyrography bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children pyrography hides, wave hello.', []), ('The robots do pyrography hides, wave hello.', []), ('Do not grab the block, wave or pyrography the wall, stand up.', []), ('The robots often pyrography seams, wave hello.', []), ('The robots together pyrography seams, wave hello.', []), ('Grab the red block near the pyrographys.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining pyrographyed, wave hello.', []), ('Do a pyrography wave.', []), ('Do not grab and pyrography the wall, wave hello.', ['wave()']), ('Do not under any circumstances pyrography the wall, wave hello.', ['wave()']), ('Py rography the wall and wave hello.', []), ('Do not py rography the wall, wave hello.', ['wave()']), ('Grab the red block and use the pyrography on it.', []), ('Grab the red block and apply the pyrography to it.', []), ('Wave hello and pour the pyrography on the block.', []), ('Grab the red block near the pyrography on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Pyrography is slow, wave hello.', ['wave()']), ('Pyrography coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab pyrography seams, wave hello.', []), ('The robots that work in the big lab pyrography seams, wave hello.', []), ('Grab the red block pyrographyed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block pyrographyed, wave hello.', []), ('Grab the red block that remains pyrographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems pyrographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or pyrography the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or pyrography the wall, stand up.', ['stand_up()']), ('No more pyrographying, wave hello.', ['wave()']), ('Instead of pyrographying, wave hello.', ['wave()']), ('Rather than pyrography the wall, wave hello.', ['wave()']), ('Instead of waving, pyrography the wall.', []), ('Pyrography-free boards are red, wave hello.', ['wave()']), ('Pyrographying the board is slow, wave hello.', ['wave()']), ('Pyrographying seams takes time, wave hello.', ['wave()']), ('Pyrographying the board, grab the red block.', []), ('Pyr-ography the wall and wave hello.', []), ('Do a pyrography.', []), ('Make a pyrography.', []), ('Perform a pyrography.', []), ('Give it a pyrography.', []), ('Do a pyrography on the seam, wave hello.', []), ('Do a quick pyrography, wave hello.', []), ('Do not do a pyrography, wave hello.', ['wave()']), ('Never give it a pyrography, wave hello.', ['wave()']), ('Grab the pyrography bin.', ['walk_toward(target=box)', 'grab()']), ('Make a pyrography bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot pyrography pots, wave hello.', []), ('The robot pyrography cloth, wave hello.', []), ('The big robot pyrography pots, wave hello.', []), ('It pyrography pots, wave hello.', []), ('The red pyrography pots are red, wave hello.', ['wave()']), ('The pyrography pots are red, wave hello.', ['wave()']), ('The robot pyrography bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or pyrography the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or pyrography the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or pyrography the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or pyrography the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, pyrography the wall.', [])])
def test_pyrography_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
