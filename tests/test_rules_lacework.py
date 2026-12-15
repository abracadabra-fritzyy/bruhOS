"""Lacework instruction must not plan the rest and report success.

No whitelist skill can lacework, so planning the rest of the instruction
would seal a successful episode for laceworking that never happened. The
planner must return no plan instead, while negated ("do not lacework",
"without laceworking", coordinated "do not grab or lacework"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old lacework bin", "my red lacework bin", "the freshly laceworked red block") --
and passive descriptions ("the red block that was laceworked", "was just
laceworked", "that got laceworked", "that is getting laceworked") plan exactly as
before, and stop still wins. "Do not only lacework ..." stays an
instruction; "do not ever again lacework ..." does not. The noun
exemption never covers a subject verb phrase ("The robot laceworks
the curtain", "The robot must lacework the curtain"), while the demonstrative form
"Grab that freshly laceworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Lacework the curtain and wave hello.', 'Laceworking the curtain, grab the red block.', 'Grab the red block, then lacework the curtain.', 'He laceworks the curtain, wave hello.', 'Never wave, lacework the curtain and grab the red block.', 'Lacework the curtain, then stand up.'])
def test_lacework_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not lacework the curtain, wave hello.', ['wave()']), ('Without laceworking the curtain, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never lacework the curtain, wave hello.', ['wave()']), ('Do not ever lacework the curtain, wave hello.', ['wave()']), ('Cannot lacework the curtain, wave hello.', ['wave()']), ("Shouldn't lacework the curtain, wave hello.", ['wave()']), ('Do not quickly lacework the curtain, wave hello.', ['wave()']), ('Grab the red block near the lacework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red lacework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly laceworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old lacework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red lacework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was laceworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly laceworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got laceworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets laceworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting laceworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or lacework the curtain, stand up.', ['stand_up()']), ('Do not grab the big red block or lacework the curtain, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_lacework():
    assert _plan('Stop laceworking the curtain.') == ['stop()']


def test_lacework_review_controls():
    assert _plan('Do not only lacework the curtain, wave hello.') == []
    assert _plan('Do not ever again lacework the curtain, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now laceworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just laceworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot laceworks the curtain, wave hello.') == []
    assert _plan('The robot must lacework the curtain, wave hello.') == []
    assert _plan('Grab that freshly laceworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or lacework the wall.', []), ('Do not merely lacework the wall, wave hello.', []), ('Do not simply lacework the wall, wave hello.', []), ('Do not solely lacework the wall, wave hello.', []), ('Grab the red block, neither wave nor lacework the wall.', ['wave()']), ('Refrain from laceworking the wall, wave hello.', ['wave()']), ('Avoid laceworking the wall, wave hello.', ['wave()']), ('Skip laceworking the wall, wave hello.', ['wave()']), ('The robots in the lab lacework seams, wave hello.', []), ('The robots that work lacework seams, wave hello.', []), ('The police lacework trays, wave hello.', []), ('The alumni lacework trays, wave hello.', []), ('Do not grab the big red block near the blue box or lacework the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly laceworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently laceworked.', ['walk_toward(target=red_block)', 'grab()']), ('Laceworking is slow, wave hello.', ['wave()']), ('Lacework bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots lacework seams, wave hello.', []), ('The big robots lacework seams, wave hello.', []), ('The robots quickly lacework seams, wave hello.', []), ('Do not just lacework the seam, wave hello.', ['wave()']), ('Do not now lacework the seam, wave hello.', ['wave()']), ('Grab the red block near the glass lacework bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children lacework hides, wave hello.', []), ('The robots do lacework hides, wave hello.', []), ('Do not grab the block, wave or lacework the wall, stand up.', []), ('The robots often lacework seams, wave hello.', []), ('The robots together lacework seams, wave hello.', []), ('Grab the red block near the laceworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining laceworked, wave hello.', []), ('Do a lacework wave.', []), ('Do not grab and lacework the wall, wave hello.', ['wave()']), ('Do not under any circumstances lacework the wall, wave hello.', ['wave()']), ('La cework the wall and wave hello.', []), ('Do not la cework the wall, wave hello.', ['wave()']), ('Grab the red block and use the lacework on it.', []), ('Grab the red block and apply the lacework to it.', []), ('Wave hello and pour the lacework on the block.', []), ('Grab the red block near the lacework on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Lacework is slow, wave hello.', ['wave()']), ('Lacework coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab lacework seams, wave hello.', []), ('The robots that work in the big lab lacework seams, wave hello.', []), ('Grab the red block laceworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block laceworked, wave hello.', []), ('Grab the red block that remains laceworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems laceworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or lacework the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or lacework the wall, stand up.', ['stand_up()']), ('No more laceworking, wave hello.', ['wave()']), ('Instead of laceworking, wave hello.', ['wave()']), ('Rather than lacework the wall, wave hello.', ['wave()']), ('Instead of waving, lacework the wall.', []), ('Lacework-free boards are red, wave hello.', ['wave()']), ('Laceworking the board is slow, wave hello.', ['wave()']), ('Laceworking seams takes time, wave hello.', ['wave()']), ('Laceworking the board, grab the red block.', []), ('Lac-ework the wall and wave hello.', []), ('Do a lacework.', []), ('Make a lacework.', []), ('Perform a lacework.', []), ('Give it a lacework.', []), ('Do a lacework on the seam, wave hello.', []), ('Do a quick lacework, wave hello.', []), ('Do not do a lacework, wave hello.', ['wave()']), ('Never give it a lacework, wave hello.', ['wave()']), ('Grab the lacework bin.', ['walk_toward(target=box)', 'grab()']), ('Make a lacework bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot lacework pots, wave hello.', []), ('The robot lacework cloth, wave hello.', []), ('The big robot lacework pots, wave hello.', []), ('It lacework pots, wave hello.', []), ('The red lacework pots are red, wave hello.', ['wave()']), ('The lacework pots are red, wave hello.', ['wave()']), ('The robot lacework bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or lacework the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or lacework the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or lacework the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or lacework the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, lacework the wall.', [])])
def test_lacework_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
