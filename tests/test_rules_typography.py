"""Typography instruction must not plan the rest and report success.

No whitelist skill can typography, so planning the rest of the instruction
would seal a successful episode for typographying that never happened. The
planner must return no plan instead, while negated ("do not typography",
"without typographying", coordinated "do not grab or typography"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old typography bin", "my red typography bin", "the freshly typographyed red block") --
and passive descriptions ("the red block that was typographyed", "was just
typographyed", "that got typographyed", "that is getting typographyed") plan exactly as
before, and stop still wins. "Do not only typography ..." stays an
instruction; "do not ever again typography ..." does not. The noun
exemption never covers a subject verb phrase ("The robot typographys
the sheet", "The robot must typography the sheet"), while the demonstrative form
"Grab that freshly typographyed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Typography the sheet and wave hello.', 'Typographying the sheet, grab the red block.', 'Grab the red block, then typography the sheet.', 'He typographys the sheet, wave hello.', 'Never wave, typography the sheet and grab the red block.', 'Typography the sheet, then stand up.'])
def test_typography_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not typography the sheet, wave hello.', ['wave()']), ('Without typographying the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never typography the sheet, wave hello.', ['wave()']), ('Do not ever typography the sheet, wave hello.', ['wave()']), ('Cannot typography the sheet, wave hello.', ['wave()']), ("Shouldn't typography the sheet, wave hello.", ['wave()']), ('Do not quickly typography the sheet, wave hello.', ['wave()']), ('Grab the red block near the typography bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red typography bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly typographyed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old typography bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red typography bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was typographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly typographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got typographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets typographyed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting typographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or typography the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or typography the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_typography():
    assert _plan('Stop typographying the sheet.') == ['stop()']


def test_typography_review_controls():
    assert _plan('Do not only typography the sheet, wave hello.') == []
    assert _plan('Do not ever again typography the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now typographyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just typographyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot typographys the sheet, wave hello.') == []
    assert _plan('The robot must typography the sheet, wave hello.') == []
    assert _plan('Grab that freshly typographyed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or typography the wall.', []), ('Do not merely typography the wall, wave hello.', []), ('Do not simply typography the wall, wave hello.', []), ('Do not solely typography the wall, wave hello.', []), ('Grab the red block, neither wave nor typography the wall.', ['wave()']), ('Refrain from typographying the wall, wave hello.', ['wave()']), ('Avoid typographying the wall, wave hello.', ['wave()']), ('Skip typographying the wall, wave hello.', ['wave()']), ('The robots in the lab typography seams, wave hello.', []), ('The robots that work typography seams, wave hello.', []), ('The police typography trays, wave hello.', []), ('The alumni typography trays, wave hello.', []), ('Do not grab the big red block near the blue box or typography the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly typographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently typographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Typographying is slow, wave hello.', ['wave()']), ('Typography bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots typography seams, wave hello.', []), ('The big robots typography seams, wave hello.', []), ('The robots quickly typography seams, wave hello.', []), ('Do not just typography the seam, wave hello.', ['wave()']), ('Do not now typography the seam, wave hello.', ['wave()']), ('Grab the red block near the glass typography bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children typography hides, wave hello.', []), ('The robots do typography hides, wave hello.', []), ('Do not grab the block, wave or typography the wall, stand up.', []), ('The robots often typography seams, wave hello.', []), ('The robots together typography seams, wave hello.', []), ('Grab the red block near the typographys.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining typographyed, wave hello.', []), ('Do a typography wave.', []), ('Do not grab and typography the wall, wave hello.', ['wave()']), ('Do not under any circumstances typography the wall, wave hello.', ['wave()']), ('Ty pography the wall and wave hello.', []), ('Do not ty pography the wall, wave hello.', ['wave()']), ('Grab the red block and use the typography on it.', []), ('Grab the red block and apply the typography to it.', []), ('Wave hello and pour the typography on the block.', []), ('Grab the red block near the typography on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Typography is slow, wave hello.', ['wave()']), ('Typography coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab typography seams, wave hello.', []), ('The robots that work in the big lab typography seams, wave hello.', []), ('Grab the red block typographyed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block typographyed, wave hello.', []), ('Grab the red block that remains typographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems typographyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or typography the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or typography the wall, stand up.', ['stand_up()']), ('No more typographying, wave hello.', ['wave()']), ('Instead of typographying, wave hello.', ['wave()']), ('Rather than typography the wall, wave hello.', ['wave()']), ('Instead of waving, typography the wall.', []), ('Typography-free boards are red, wave hello.', ['wave()']), ('Typographying the board is slow, wave hello.', ['wave()']), ('Typographying seams takes time, wave hello.', ['wave()']), ('Typographying the board, grab the red block.', []), ('Typ-ography the wall and wave hello.', []), ('Do a typography.', []), ('Make a typography.', []), ('Perform a typography.', []), ('Give it a typography.', []), ('Do a typography on the seam, wave hello.', []), ('Do a quick typography, wave hello.', []), ('Do not do a typography, wave hello.', ['wave()']), ('Never give it a typography, wave hello.', ['wave()']), ('Grab the typography bin.', ['walk_toward(target=box)', 'grab()']), ('Make a typography bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot typography pots, wave hello.', []), ('The robot typography cloth, wave hello.', []), ('The big robot typography pots, wave hello.', []), ('It typography pots, wave hello.', []), ('The red typography pots are red, wave hello.', ['wave()']), ('The typography pots are red, wave hello.', ['wave()']), ('The robot typography bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or typography the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or typography the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or typography the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or typography the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, typography the wall.', [])])
def test_typography_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
