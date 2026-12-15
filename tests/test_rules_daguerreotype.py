"""Daguerreotype instruction must not plan the rest and report success.

No whitelist skill can daguerreotype, so planning the rest of the instruction
would seal a successful episode for daguerreotyping that never happened. The
planner must return no plan instead, while negated ("do not daguerreotype",
"without daguerreotyping", coordinated "do not grab or daguerreotype"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old daguerreotype bin", "my red daguerreotype bin", "the freshly daguerreotyped red block") --
and passive descriptions ("the red block that was daguerreotyped", "was just
daguerreotyped", "that got daguerreotyped", "that is getting daguerreotyped") plan exactly as
before, and stop still wins. "Do not only daguerreotype ..." stays an
instruction; "do not ever again daguerreotype ..." does not. The noun
exemption never covers a subject verb phrase ("The robot daguerreotypes
the plate", "The robot must daguerreotype the plate"), while the demonstrative form
"Grab that freshly daguerreotyped red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Daguerreotype the plate and wave hello.', 'Daguerreotyping the plate, grab the red block.', 'Grab the red block, then daguerreotype the plate.', 'He daguerreotypes the plate, wave hello.', 'Never wave, daguerreotype the plate and grab the red block.', 'Daguerreotype the plate, then stand up.'])
def test_daguerreotype_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not daguerreotype the plate, wave hello.', ['wave()']), ('Without daguerreotyping the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never daguerreotype the plate, wave hello.', ['wave()']), ('Do not ever daguerreotype the plate, wave hello.', ['wave()']), ('Cannot daguerreotype the plate, wave hello.', ['wave()']), ("Shouldn't daguerreotype the plate, wave hello.", ['wave()']), ('Do not quickly daguerreotype the plate, wave hello.', ['wave()']), ('Grab the red block near the daguerreotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red daguerreotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly daguerreotyped red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old daguerreotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red daguerreotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was daguerreotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly daguerreotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got daguerreotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets daguerreotyped every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting daguerreotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or daguerreotype the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or daguerreotype the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_daguerreotype():
    assert _plan('Stop daguerreotyping the plate.') == ['stop()']


def test_daguerreotype_review_controls():
    assert _plan('Do not only daguerreotype the plate, wave hello.') == []
    assert _plan('Do not ever again daguerreotype the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now daguerreotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just daguerreotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot daguerreotypes the plate, wave hello.') == []
    assert _plan('The robot must daguerreotype the plate, wave hello.') == []
    assert _plan('Grab that freshly daguerreotyped red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or daguerreotype the wall.', []), ('Do not merely daguerreotype the wall, wave hello.', []), ('Do not simply daguerreotype the wall, wave hello.', []), ('Do not solely daguerreotype the wall, wave hello.', []), ('Grab the red block, neither wave nor daguerreotype the wall.', ['wave()']), ('Refrain from daguerreotyping the wall, wave hello.', ['wave()']), ('Avoid daguerreotyping the wall, wave hello.', ['wave()']), ('Skip daguerreotyping the wall, wave hello.', ['wave()']), ('The robots in the lab daguerreotype seams, wave hello.', []), ('The robots that work daguerreotype seams, wave hello.', []), ('The police daguerreotype trays, wave hello.', []), ('The alumni daguerreotype trays, wave hello.', []), ('Do not grab the big red block near the blue box or daguerreotype the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly daguerreotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently daguerreotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Daguerreotyping is slow, wave hello.', ['wave()']), ('Daguerreotype bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots daguerreotype seams, wave hello.', []), ('The big robots daguerreotype seams, wave hello.', []), ('The robots quickly daguerreotype seams, wave hello.', []), ('Do not just daguerreotype the seam, wave hello.', ['wave()']), ('Do not now daguerreotype the seam, wave hello.', ['wave()']), ('Grab the red block near the glass daguerreotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children daguerreotype hides, wave hello.', []), ('The robots do daguerreotype hides, wave hello.', []), ('Do not grab the block, wave or daguerreotype the wall, stand up.', []), ('The robots often daguerreotype seams, wave hello.', []), ('The robots together daguerreotype seams, wave hello.', []), ('Grab the red block near the daguerreotypes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining daguerreotyped, wave hello.', []), ('Do a daguerreotype wave.', []), ('Do not grab and daguerreotype the wall, wave hello.', ['wave()']), ('Do not under any circumstances daguerreotype the wall, wave hello.', ['wave()']), ('Da guerreotype the wall and wave hello.', []), ('Do not da guerreotype the wall, wave hello.', ['wave()']), ('Grab the red block and use the daguerreotype on it.', []), ('Grab the red block and apply the daguerreotype to it.', []), ('Wave hello and pour the daguerreotype on the block.', []), ('Grab the red block near the daguerreotype on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Daguerreotype is slow, wave hello.', ['wave()']), ('Daguerreotype coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab daguerreotype seams, wave hello.', []), ('The robots that work in the big lab daguerreotype seams, wave hello.', []), ('Grab the red block daguerreotyped yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block daguerreotyped, wave hello.', []), ('Grab the red block that remains daguerreotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems daguerreotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or daguerreotype the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or daguerreotype the wall, stand up.', ['stand_up()']), ('No more daguerreotyping, wave hello.', ['wave()']), ('Instead of daguerreotyping, wave hello.', ['wave()']), ('Rather than daguerreotype the wall, wave hello.', ['wave()']), ('Instead of waving, daguerreotype the wall.', []), ('Daguerreotype-free boards are red, wave hello.', ['wave()']), ('Daguerreotyping the board is slow, wave hello.', ['wave()']), ('Daguerreotyping seams takes time, wave hello.', ['wave()']), ('Daguerreotyping the board, grab the red block.', []), ('Dag-uerreotype the wall and wave hello.', []), ('Do a daguerreotype.', []), ('Make a daguerreotype.', []), ('Perform a daguerreotype.', []), ('Give it a daguerreotype.', []), ('Do a daguerreotype on the seam, wave hello.', []), ('Do a quick daguerreotype, wave hello.', []), ('Do not do a daguerreotype, wave hello.', ['wave()']), ('Never give it a daguerreotype, wave hello.', ['wave()']), ('Grab the daguerreotype bin.', ['walk_toward(target=box)', 'grab()']), ('Make a daguerreotype bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot daguerreotype pots, wave hello.', []), ('The robot daguerreotype cloth, wave hello.', []), ('The big robot daguerreotype pots, wave hello.', []), ('It daguerreotype pots, wave hello.', []), ('The red daguerreotype pots are red, wave hello.', ['wave()']), ('The daguerreotype pots are red, wave hello.', ['wave()']), ('The robot daguerreotype bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or daguerreotype the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or daguerreotype the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or daguerreotype the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or daguerreotype the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, daguerreotype the wall.', [])])
def test_daguerreotype_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
