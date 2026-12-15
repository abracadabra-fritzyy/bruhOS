"""Intarsia instruction must not plan the rest and report success.

No whitelist skill can intarsia, so planning the rest of the instruction
would seal a successful episode for intarsiaing that never happened. The
planner must return no plan instead, while negated ("do not intarsia",
"without intarsiaing", coordinated "do not grab or intarsia"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old intarsia bin", "my red intarsia bin", "the freshly intarsiaed red block") --
and passive descriptions ("the red block that was intarsiaed", "was just
intarsiaed", "that got intarsiaed", "that is getting intarsiaed") plan exactly as
before, and stop still wins. "Do not only intarsia ..." stays an
instruction; "do not ever again intarsia ..." does not. The noun
exemption never covers a subject verb phrase ("The robot intarsias
the panel", "The robot must intarsia the panel"), while the demonstrative form
"Grab that freshly intarsiaed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Intarsia the panel and wave hello.', 'Intarsiaing the panel, grab the red block.', 'Grab the red block, then intarsia the panel.', 'He intarsias the panel, wave hello.', 'Never wave, intarsia the panel and grab the red block.', 'Intarsia the panel, then stand up.'])
def test_intarsia_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not intarsia the panel, wave hello.', ['wave()']), ('Without intarsiaing the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never intarsia the panel, wave hello.', ['wave()']), ('Do not ever intarsia the panel, wave hello.', ['wave()']), ('Cannot intarsia the panel, wave hello.', ['wave()']), ("Shouldn't intarsia the panel, wave hello.", ['wave()']), ('Do not quickly intarsia the panel, wave hello.', ['wave()']), ('Grab the red block near the intarsia bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red intarsia bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly intarsiaed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old intarsia bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red intarsia bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was intarsiaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly intarsiaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got intarsiaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets intarsiaed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting intarsiaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or intarsia the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or intarsia the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_intarsia():
    assert _plan('Stop intarsiaing the panel.') == ['stop()']


def test_intarsia_review_controls():
    assert _plan('Do not only intarsia the panel, wave hello.') == []
    assert _plan('Do not ever again intarsia the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now intarsiaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just intarsiaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot intarsias the panel, wave hello.') == []
    assert _plan('The robot must intarsia the panel, wave hello.') == []
    assert _plan('Grab that freshly intarsiaed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or intarsia the wall.', []), ('Do not merely intarsia the wall, wave hello.', []), ('Do not simply intarsia the wall, wave hello.', []), ('Do not solely intarsia the wall, wave hello.', []), ('Grab the red block, neither wave nor intarsia the wall.', ['wave()']), ('Refrain from intarsiaing the wall, wave hello.', ['wave()']), ('Avoid intarsiaing the wall, wave hello.', ['wave()']), ('Skip intarsiaing the wall, wave hello.', ['wave()']), ('The robots in the lab intarsia seams, wave hello.', []), ('The robots that work intarsia seams, wave hello.', []), ('The police intarsia trays, wave hello.', []), ('The alumni intarsia trays, wave hello.', []), ('Do not grab the big red block near the blue box or intarsia the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly intarsiaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently intarsiaed.', ['walk_toward(target=red_block)', 'grab()']), ('Intarsiaing is slow, wave hello.', ['wave()']), ('Intarsia bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots intarsia seams, wave hello.', []), ('The big robots intarsia seams, wave hello.', []), ('The robots quickly intarsia seams, wave hello.', []), ('Do not just intarsia the seam, wave hello.', ['wave()']), ('Do not now intarsia the seam, wave hello.', ['wave()']), ('Grab the red block near the glass intarsia bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children intarsia hides, wave hello.', []), ('The robots do intarsia hides, wave hello.', []), ('Do not grab the block, wave or intarsia the wall, stand up.', []), ('The robots often intarsia seams, wave hello.', []), ('The robots together intarsia seams, wave hello.', []), ('Grab the red block near the intarsias.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining intarsiaed, wave hello.', []), ('Do a intarsia wave.', []), ('Do not grab and intarsia the wall, wave hello.', ['wave()']), ('Do not under any circumstances intarsia the wall, wave hello.', ['wave()']), ('In tarsia the wall and wave hello.', []), ('Do not in tarsia the wall, wave hello.', ['wave()']), ('Grab the red block and use the intarsia on it.', []), ('Grab the red block and apply the intarsia to it.', []), ('Wave hello and pour the intarsia on the block.', []), ('Grab the red block near the intarsia on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Intarsia is slow, wave hello.', ['wave()']), ('Intarsia coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab intarsia seams, wave hello.', []), ('The robots that work in the big lab intarsia seams, wave hello.', []), ('Grab the red block intarsiaed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block intarsiaed, wave hello.', []), ('Grab the red block that remains intarsiaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems intarsiaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or intarsia the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or intarsia the wall, stand up.', ['stand_up()']), ('No more intarsiaing, wave hello.', ['wave()']), ('Instead of intarsiaing, wave hello.', ['wave()']), ('Rather than intarsia the wall, wave hello.', ['wave()']), ('Instead of waving, intarsia the wall.', []), ('Intarsia-free boards are red, wave hello.', ['wave()']), ('Intarsiaing the board is slow, wave hello.', ['wave()']), ('Intarsiaing seams takes time, wave hello.', ['wave()']), ('Intarsiaing the board, grab the red block.', []), ('Int-arsia the wall and wave hello.', []), ('Do a intarsia.', []), ('Make a intarsia.', []), ('Perform a intarsia.', []), ('Give it a intarsia.', []), ('Do a intarsia on the seam, wave hello.', []), ('Do a quick intarsia, wave hello.', []), ('Do not do a intarsia, wave hello.', ['wave()']), ('Never give it a intarsia, wave hello.', ['wave()']), ('Grab the intarsia bin.', ['walk_toward(target=box)', 'grab()']), ('Make a intarsia bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot intarsia pots, wave hello.', []), ('The robot intarsia cloth, wave hello.', []), ('The big robot intarsia pots, wave hello.', []), ('It intarsia pots, wave hello.', []), ('The red intarsia pots are red, wave hello.', ['wave()']), ('The intarsia pots are red, wave hello.', ['wave()']), ('The robot intarsia bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or intarsia the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or intarsia the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or intarsia the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or intarsia the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, intarsia the wall.', [])])
def test_intarsia_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
