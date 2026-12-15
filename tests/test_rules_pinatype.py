"""Pinatype instruction must not plan the rest and report success.

No whitelist skill can pinatype, so planning the rest of the instruction
would seal a successful episode for pinatyping that never happened. The
planner must return no plan instead, while negated ("do not pinatype",
"without pinatyping", coordinated "do not grab or pinatype"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old pinatype bin", "my red pinatype bin", "the freshly pinatyped red block") --
and passive descriptions ("the red block that was pinatyped", "was just
pinatyped", "that got pinatyped", "that is getting pinatyped") plan exactly as
before, and stop still wins. "Do not only pinatype ..." stays an
instruction; "do not ever again pinatype ..." does not. The noun
exemption never covers a subject verb phrase ("The robot pinatypes
the sheet", "The robot must pinatype the sheet"), while the demonstrative form
"Grab that freshly pinatyped red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Pinatype the sheet and wave hello.', 'Pinatyping the sheet, grab the red block.', 'Grab the red block, then pinatype the sheet.', 'He pinatypes the sheet, wave hello.', 'Never wave, pinatype the sheet and grab the red block.', 'Pinatype the sheet, then stand up.'])
def test_pinatype_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not pinatype the sheet, wave hello.', ['wave()']), ('Without pinatyping the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never pinatype the sheet, wave hello.', ['wave()']), ('Do not ever pinatype the sheet, wave hello.', ['wave()']), ('Cannot pinatype the sheet, wave hello.', ['wave()']), ("Shouldn't pinatype the sheet, wave hello.", ['wave()']), ('Do not quickly pinatype the sheet, wave hello.', ['wave()']), ('Grab the red block near the pinatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red pinatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly pinatyped red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old pinatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red pinatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was pinatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly pinatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got pinatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets pinatyped every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting pinatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or pinatype the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or pinatype the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_pinatype():
    assert _plan('Stop pinatyping the sheet.') == ['stop()']


def test_pinatype_review_controls():
    assert _plan('Do not only pinatype the sheet, wave hello.') == []
    assert _plan('Do not ever again pinatype the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now pinatyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just pinatyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot pinatypes the sheet, wave hello.') == []
    assert _plan('The robot must pinatype the sheet, wave hello.') == []
    assert _plan('Grab that freshly pinatyped red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or pinatype the wall.', []), ('Do not merely pinatype the wall, wave hello.', []), ('Do not simply pinatype the wall, wave hello.', []), ('Do not solely pinatype the wall, wave hello.', []), ('Grab the red block, neither wave nor pinatype the wall.', ['wave()']), ('Refrain from pinatyping the wall, wave hello.', ['wave()']), ('Avoid pinatyping the wall, wave hello.', ['wave()']), ('Skip pinatyping the wall, wave hello.', ['wave()']), ('The robots in the lab pinatype seams, wave hello.', []), ('The robots that work pinatype seams, wave hello.', []), ('The police pinatype trays, wave hello.', []), ('The alumni pinatype trays, wave hello.', []), ('Do not grab the big red block near the blue box or pinatype the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly pinatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently pinatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Pinatyping is slow, wave hello.', ['wave()']), ('Pinatype bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots pinatype seams, wave hello.', []), ('The big robots pinatype seams, wave hello.', []), ('The robots quickly pinatype seams, wave hello.', []), ('Do not just pinatype the seam, wave hello.', ['wave()']), ('Do not now pinatype the seam, wave hello.', ['wave()']), ('Grab the red block near the glass pinatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children pinatype hides, wave hello.', []), ('The robots do pinatype hides, wave hello.', []), ('Do not grab the block, wave or pinatype the wall, stand up.', []), ('The robots often pinatype seams, wave hello.', []), ('The robots together pinatype seams, wave hello.', []), ('Grab the red block near the pinatypes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining pinatyped, wave hello.', []), ('Do a pinatype wave.', []), ('Do not grab and pinatype the wall, wave hello.', ['wave()']), ('Do not under any circumstances pinatype the wall, wave hello.', ['wave()']), ('Pi natype the wall and wave hello.', []), ('Do not pi natype the wall, wave hello.', ['wave()']), ('Grab the red block and use the pinatype on it.', []), ('Grab the red block and apply the pinatype to it.', []), ('Wave hello and pour the pinatype on the block.', []), ('Grab the red block near the pinatype on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Pinatype is slow, wave hello.', ['wave()']), ('Pinatype coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab pinatype seams, wave hello.', []), ('The robots that work in the big lab pinatype seams, wave hello.', []), ('Grab the red block pinatyped yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block pinatyped, wave hello.', []), ('Grab the red block that remains pinatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems pinatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or pinatype the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or pinatype the wall, stand up.', ['stand_up()']), ('No more pinatyping, wave hello.', ['wave()']), ('Instead of pinatyping, wave hello.', ['wave()']), ('Rather than pinatype the wall, wave hello.', ['wave()']), ('Instead of waving, pinatype the wall.', []), ('Pinatype-free boards are red, wave hello.', ['wave()']), ('Pinatyping the board is slow, wave hello.', ['wave()']), ('Pinatyping seams takes time, wave hello.', ['wave()']), ('Pinatyping the board, grab the red block.', []), ('Pin-atype the wall and wave hello.', []), ('Do a pinatype.', []), ('Make a pinatype.', []), ('Perform a pinatype.', []), ('Give it a pinatype.', []), ('Do a pinatype on the seam, wave hello.', []), ('Do a quick pinatype, wave hello.', []), ('Do not do a pinatype, wave hello.', ['wave()']), ('Never give it a pinatype, wave hello.', ['wave()']), ('Grab the pinatype bin.', ['walk_toward(target=box)', 'grab()']), ('Make a pinatype bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot pinatype pots, wave hello.', []), ('The robot pinatype cloth, wave hello.', []), ('The big robot pinatype pots, wave hello.', []), ('It pinatype pots, wave hello.', []), ('The red pinatype pots are red, wave hello.', ['wave()']), ('The pinatype pots are red, wave hello.', ['wave()']), ('The robot pinatype bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or pinatype the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or pinatype the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or pinatype the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or pinatype the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, pinatype the wall.', [])])
def test_pinatype_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
