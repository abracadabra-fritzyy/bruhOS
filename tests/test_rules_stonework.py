"""Stonework instruction must not plan the rest and report success.

No whitelist skill can stonework, so planning the rest of the instruction
would seal a successful episode for stoneworking that never happened. The
planner must return no plan instead, while negated ("do not stonework",
"without stoneworking", coordinated "do not grab or stonework"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old stonework bin", "my red stonework bin", "the freshly stoneworked red block") --
and passive descriptions ("the red block that was stoneworked", "was just
stoneworked", "that got stoneworked", "that is getting stoneworked") plan exactly as
before, and stop still wins. "Do not only stonework ..." stays an
instruction; "do not ever again stonework ..." does not. The noun
exemption never covers a subject verb phrase ("The robot stoneworks
the arch", "The robot must stonework the arch"), while the demonstrative form
"Grab that freshly stoneworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Stonework the arch and wave hello.', 'Stoneworking the arch, grab the red block.', 'Grab the red block, then stonework the arch.', 'He stoneworks the arch, wave hello.', 'Never wave, stonework the arch and grab the red block.', 'Stonework the arch, then stand up.'])
def test_stonework_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not stonework the arch, wave hello.', ['wave()']), ('Without stoneworking the arch, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never stonework the arch, wave hello.', ['wave()']), ('Do not ever stonework the arch, wave hello.', ['wave()']), ('Cannot stonework the arch, wave hello.', ['wave()']), ("Shouldn't stonework the arch, wave hello.", ['wave()']), ('Do not quickly stonework the arch, wave hello.', ['wave()']), ('Grab the red block near the stonework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red stonework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly stoneworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old stonework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red stonework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was stoneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly stoneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got stoneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets stoneworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting stoneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or stonework the arch, stand up.', ['stand_up()']), ('Do not grab the big red block or stonework the arch, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_stonework():
    assert _plan('Stop stoneworking the arch.') == ['stop()']


def test_stonework_review_controls():
    assert _plan('Do not only stonework the arch, wave hello.') == []
    assert _plan('Do not ever again stonework the arch, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now stoneworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just stoneworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot stoneworks the arch, wave hello.') == []
    assert _plan('The robot must stonework the arch, wave hello.') == []
    assert _plan('Grab that freshly stoneworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or stonework the wall.', []), ('Do not merely stonework the wall, wave hello.', []), ('Do not simply stonework the wall, wave hello.', []), ('Do not solely stonework the wall, wave hello.', []), ('Grab the red block, neither wave nor stonework the wall.', ['wave()']), ('Refrain from stoneworking the wall, wave hello.', ['wave()']), ('Avoid stoneworking the wall, wave hello.', ['wave()']), ('Skip stoneworking the wall, wave hello.', ['wave()']), ('The robots in the lab stonework seams, wave hello.', []), ('The robots that work stonework seams, wave hello.', []), ('The police stonework trays, wave hello.', []), ('The alumni stonework trays, wave hello.', []), ('Do not grab the big red block near the blue box or stonework the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly stoneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently stoneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Stoneworking is slow, wave hello.', ['wave()']), ('Stonework bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots stonework seams, wave hello.', []), ('The big robots stonework seams, wave hello.', []), ('The robots quickly stonework seams, wave hello.', []), ('Do not just stonework the seam, wave hello.', ['wave()']), ('Do not now stonework the seam, wave hello.', ['wave()']), ('Grab the red block near the glass stonework bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children stonework hides, wave hello.', []), ('The robots do stonework hides, wave hello.', []), ('Do not grab the block, wave or stonework the wall, stand up.', []), ('The robots often stonework seams, wave hello.', []), ('The robots together stonework seams, wave hello.', []), ('Grab the red block near the stoneworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining stoneworked, wave hello.', []), ('Do a stonework wave.', []), ('Do not grab and stonework the wall, wave hello.', ['wave()']), ('Do not under any circumstances stonework the wall, wave hello.', ['wave()']), ('St onework the wall and wave hello.', []), ('Do not st onework the wall, wave hello.', ['wave()']), ('Grab the red block and use the stonework on it.', []), ('Grab the red block and apply the stonework to it.', []), ('Wave hello and pour the stonework on the block.', []), ('Grab the red block near the stonework on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Stonework is slow, wave hello.', ['wave()']), ('Stonework coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab stonework seams, wave hello.', []), ('The robots that work in the big lab stonework seams, wave hello.', []), ('Grab the red block stoneworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block stoneworked, wave hello.', []), ('Grab the red block that remains stoneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems stoneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or stonework the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or stonework the wall, stand up.', ['stand_up()']), ('No more stoneworking, wave hello.', ['wave()']), ('Instead of stoneworking, wave hello.', ['wave()']), ('Rather than stonework the wall, wave hello.', ['wave()']), ('Instead of waving, stonework the wall.', []), ('Stonework-free boards are red, wave hello.', ['wave()']), ('Stoneworking the board is slow, wave hello.', ['wave()']), ('Stoneworking seams takes time, wave hello.', ['wave()']), ('Stoneworking the board, grab the red block.', []), ('Sto-nework the wall and wave hello.', []), ('Do a stonework.', []), ('Make a stonework.', []), ('Perform a stonework.', []), ('Give it a stonework.', []), ('Do a stonework on the seam, wave hello.', []), ('Do a quick stonework, wave hello.', []), ('Do not do a stonework, wave hello.', ['wave()']), ('Never give it a stonework, wave hello.', ['wave()']), ('Grab the stonework bin.', ['walk_toward(target=box)', 'grab()']), ('Make a stonework bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot stonework pots, wave hello.', []), ('The robot stonework cloth, wave hello.', []), ('The big robot stonework pots, wave hello.', []), ('It stonework pots, wave hello.', []), ('The red stonework pots are red, wave hello.', ['wave()']), ('The stonework pots are red, wave hello.', ['wave()']), ('The robot stonework bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or stonework the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or stonework the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or stonework the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or stonework the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, stonework the wall.', [])])
def test_stonework_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
