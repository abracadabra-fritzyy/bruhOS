"""Taxidermy instruction must not plan the rest and report success.

No whitelist skill can taxidermy, so planning the rest of the instruction
would seal a successful episode for taxidermying that never happened. The
planner must return no plan instead, while negated ("do not taxidermy",
"without taxidermying", coordinated "do not grab or taxidermy"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old taxidermy bin", "my red taxidermy bin", "the freshly taxidermyed red block") --
and passive descriptions ("the red block that was taxidermyed", "was just
taxidermyed", "that got taxidermyed", "that is getting taxidermyed") plan exactly as
before, and stop still wins. "Do not only taxidermy ..." stays an
instruction; "do not ever again taxidermy ..." does not. The noun
exemption never covers a subject verb phrase ("The robot taxidermys
the owl", "The robot must taxidermy the owl"), while the demonstrative form
"Grab that freshly taxidermyed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Taxidermy the owl and wave hello.', 'Taxidermying the owl, grab the red block.', 'Grab the red block, then taxidermy the owl.', 'He taxidermys the owl, wave hello.', 'Never wave, taxidermy the owl and grab the red block.', 'Taxidermy the owl, then stand up.'])
def test_taxidermy_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not taxidermy the owl, wave hello.', ['wave()']), ('Without taxidermying the owl, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never taxidermy the owl, wave hello.', ['wave()']), ('Do not ever taxidermy the owl, wave hello.', ['wave()']), ('Cannot taxidermy the owl, wave hello.', ['wave()']), ("Shouldn't taxidermy the owl, wave hello.", ['wave()']), ('Do not quickly taxidermy the owl, wave hello.', ['wave()']), ('Grab the red block near the taxidermy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red taxidermy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly taxidermyed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old taxidermy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red taxidermy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was taxidermyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly taxidermyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got taxidermyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets taxidermyed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting taxidermyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or taxidermy the owl, stand up.', ['stand_up()']), ('Do not grab the big red block or taxidermy the owl, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_taxidermy():
    assert _plan('Stop taxidermying the owl.') == ['stop()']


def test_taxidermy_review_controls():
    assert _plan('Do not only taxidermy the owl, wave hello.') == []
    assert _plan('Do not ever again taxidermy the owl, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now taxidermyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just taxidermyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot taxidermys the owl, wave hello.') == []
    assert _plan('The robot must taxidermy the owl, wave hello.') == []
    assert _plan('Grab that freshly taxidermyed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or taxidermy the wall.', []), ('Do not merely taxidermy the wall, wave hello.', []), ('Do not simply taxidermy the wall, wave hello.', []), ('Do not solely taxidermy the wall, wave hello.', []), ('Grab the red block, neither wave nor taxidermy the wall.', ['wave()']), ('Refrain from taxidermying the wall, wave hello.', ['wave()']), ('Avoid taxidermying the wall, wave hello.', ['wave()']), ('Skip taxidermying the wall, wave hello.', ['wave()']), ('The robots in the lab taxidermy seams, wave hello.', []), ('The robots that work taxidermy seams, wave hello.', []), ('The police taxidermy trays, wave hello.', []), ('The alumni taxidermy trays, wave hello.', []), ('Do not grab the big red block near the blue box or taxidermy the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly taxidermyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently taxidermyed.', ['walk_toward(target=red_block)', 'grab()']), ('Taxidermying is slow, wave hello.', ['wave()']), ('Taxidermy bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots taxidermy seams, wave hello.', []), ('The big robots taxidermy seams, wave hello.', []), ('The robots quickly taxidermy seams, wave hello.', []), ('Do not just taxidermy the seam, wave hello.', ['wave()']), ('Do not now taxidermy the seam, wave hello.', ['wave()']), ('Grab the red block near the glass taxidermy bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children taxidermy hides, wave hello.', []), ('The robots do taxidermy hides, wave hello.', []), ('Do not grab the block, wave or taxidermy the wall, stand up.', []), ('The robots often taxidermy seams, wave hello.', []), ('The robots together taxidermy seams, wave hello.', []), ('Grab the red block near the taxidermys.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining taxidermyed, wave hello.', []), ('Do a taxidermy wave.', []), ('Do not grab and taxidermy the wall, wave hello.', ['wave()']), ('Do not under any circumstances taxidermy the wall, wave hello.', ['wave()']), ('Ta xidermy the wall and wave hello.', []), ('Do not ta xidermy the wall, wave hello.', ['wave()']), ('Grab the red block and use the taxidermy on it.', []), ('Grab the red block and apply the taxidermy to it.', []), ('Wave hello and pour the taxidermy on the block.', []), ('Grab the red block near the taxidermy on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Taxidermy is slow, wave hello.', ['wave()']), ('Taxidermy coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab taxidermy seams, wave hello.', []), ('The robots that work in the big lab taxidermy seams, wave hello.', []), ('Grab the red block taxidermyed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block taxidermyed, wave hello.', []), ('Grab the red block that remains taxidermyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems taxidermyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or taxidermy the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or taxidermy the wall, stand up.', ['stand_up()']), ('No more taxidermying, wave hello.', ['wave()']), ('Instead of taxidermying, wave hello.', ['wave()']), ('Rather than taxidermy the wall, wave hello.', ['wave()']), ('Instead of waving, taxidermy the wall.', []), ('Taxidermy-free boards are red, wave hello.', ['wave()']), ('Taxidermying the board is slow, wave hello.', ['wave()']), ('Taxidermying seams takes time, wave hello.', ['wave()']), ('Taxidermying the board, grab the red block.', []), ('Tax-idermy the wall and wave hello.', []), ('Do a taxidermy.', []), ('Make a taxidermy.', []), ('Perform a taxidermy.', []), ('Give it a taxidermy.', []), ('Do a taxidermy on the seam, wave hello.', []), ('Do a quick taxidermy, wave hello.', []), ('Do not do a taxidermy, wave hello.', ['wave()']), ('Never give it a taxidermy, wave hello.', ['wave()']), ('Grab the taxidermy bin.', ['walk_toward(target=box)', 'grab()']), ('Make a taxidermy bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot taxidermy pots, wave hello.', []), ('The robot taxidermy cloth, wave hello.', []), ('The big robot taxidermy pots, wave hello.', []), ('It taxidermy pots, wave hello.', []), ('The red taxidermy pots are red, wave hello.', ['wave()']), ('The taxidermy pots are red, wave hello.', ['wave()']), ('The robot taxidermy bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or taxidermy the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or taxidermy the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or taxidermy the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or taxidermy the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, taxidermy the wall.', [])])
def test_taxidermy_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
