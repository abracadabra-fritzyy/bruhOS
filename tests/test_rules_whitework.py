"""Whitework instruction must not plan the rest and report success.

No whitelist skill can whitework, so planning the rest of the instruction
would seal a successful episode for whiteworking that never happened. The
planner must return no plan instead, while negated ("do not whitework",
"without whiteworking", coordinated "do not grab or whitework"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old whitework bin", "my red whitework bin", "the freshly whiteworked red block") --
and passive descriptions ("the red block that was whiteworked", "was just
whiteworked", "that got whiteworked", "that is getting whiteworked") plan exactly as
before, and stop still wins. "Do not only whitework ..." stays an
instruction; "do not ever again whitework ..." does not. The noun
exemption never covers a subject verb phrase ("The robot whiteworks
the cloth", "The robot must whitework the cloth"), while the demonstrative form
"Grab that freshly whiteworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Whitework the cloth and wave hello.', 'Whiteworking the cloth, grab the red block.', 'Grab the red block, then whitework the cloth.', 'He whiteworks the cloth, wave hello.', 'Never wave, whitework the cloth and grab the red block.', 'Whitework the cloth, then stand up.'])
def test_whitework_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not whitework the cloth, wave hello.', ['wave()']), ('Without whiteworking the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never whitework the cloth, wave hello.', ['wave()']), ('Do not ever whitework the cloth, wave hello.', ['wave()']), ('Cannot whitework the cloth, wave hello.', ['wave()']), ("Shouldn't whitework the cloth, wave hello.", ['wave()']), ('Do not quickly whitework the cloth, wave hello.', ['wave()']), ('Grab the red block near the whitework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red whitework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly whiteworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old whitework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red whitework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was whiteworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly whiteworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got whiteworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets whiteworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting whiteworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or whitework the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or whitework the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_whitework():
    assert _plan('Stop whiteworking the cloth.') == ['stop()']


def test_whitework_review_controls():
    assert _plan('Do not only whitework the cloth, wave hello.') == []
    assert _plan('Do not ever again whitework the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now whiteworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just whiteworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot whiteworks the cloth, wave hello.') == []
    assert _plan('The robot must whitework the cloth, wave hello.') == []
    assert _plan('Grab that freshly whiteworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or whitework the wall.', []), ('Do not merely whitework the wall, wave hello.', []), ('Do not simply whitework the wall, wave hello.', []), ('Do not solely whitework the wall, wave hello.', []), ('Grab the red block, neither wave nor whitework the wall.', ['wave()']), ('Refrain from whiteworking the wall, wave hello.', ['wave()']), ('Avoid whiteworking the wall, wave hello.', ['wave()']), ('Skip whiteworking the wall, wave hello.', ['wave()']), ('The robots in the lab whitework seams, wave hello.', []), ('The robots that work whitework seams, wave hello.', []), ('The police whitework trays, wave hello.', []), ('The alumni whitework trays, wave hello.', []), ('Do not grab the big red block near the blue box or whitework the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly whiteworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently whiteworked.', ['walk_toward(target=red_block)', 'grab()']), ('Whiteworking is slow, wave hello.', ['wave()']), ('Whitework bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots whitework seams, wave hello.', []), ('The big robots whitework seams, wave hello.', []), ('The robots quickly whitework seams, wave hello.', []), ('Do not just whitework the seam, wave hello.', ['wave()']), ('Do not now whitework the seam, wave hello.', ['wave()']), ('Grab the red block near the glass whitework bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children whitework hides, wave hello.', []), ('The robots do whitework hides, wave hello.', []), ('Do not grab the block, wave or whitework the wall, stand up.', []), ('The robots often whitework seams, wave hello.', []), ('The robots together whitework seams, wave hello.', []), ('Grab the red block near the whiteworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining whiteworked, wave hello.', []), ('Do a whitework wave.', []), ('Do not grab and whitework the wall, wave hello.', ['wave()']), ('Do not under any circumstances whitework the wall, wave hello.', ['wave()']), ('Wh itework the wall and wave hello.', []), ('Do not wh itework the wall, wave hello.', ['wave()']), ('Grab the red block and use the whitework on it.', []), ('Grab the red block and apply the whitework to it.', []), ('Wave hello and pour the whitework on the block.', []), ('Grab the red block near the whitework on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Whitework is slow, wave hello.', ['wave()']), ('Whitework coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab whitework seams, wave hello.', []), ('The robots that work in the big lab whitework seams, wave hello.', []), ('Grab the red block whiteworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block whiteworked, wave hello.', []), ('Grab the red block that remains whiteworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems whiteworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or whitework the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or whitework the wall, stand up.', ['stand_up()']), ('No more whiteworking, wave hello.', ['wave()']), ('Instead of whiteworking, wave hello.', ['wave()']), ('Rather than whitework the wall, wave hello.', ['wave()']), ('Instead of waving, whitework the wall.', []), ('Whitework-free boards are red, wave hello.', ['wave()']), ('Whiteworking the board is slow, wave hello.', ['wave()']), ('Whiteworking seams takes time, wave hello.', ['wave()']), ('Whiteworking the board, grab the red block.', []), ('Whi-tework the wall and wave hello.', []), ('Do a whitework.', []), ('Make a whitework.', []), ('Perform a whitework.', []), ('Give it a whitework.', []), ('Do a whitework on the seam, wave hello.', []), ('Do a quick whitework, wave hello.', []), ('Do not do a whitework, wave hello.', ['wave()']), ('Never give it a whitework, wave hello.', ['wave()']), ('Grab the whitework bin.', ['walk_toward(target=box)', 'grab()']), ('Make a whitework bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot whitework pots, wave hello.', []), ('The robot whitework cloth, wave hello.', []), ('The big robot whitework pots, wave hello.', []), ('It whitework pots, wave hello.', []), ('The red whitework pots are red, wave hello.', ['wave()']), ('The whitework pots are red, wave hello.', ['wave()']), ('The robot whitework bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or whitework the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or whitework the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or whitework the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or whitework the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, whitework the wall.', [])])
def test_whitework_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
