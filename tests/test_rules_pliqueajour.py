"""Pliqueajour instruction must not plan the rest and report success.

No whitelist skill can pliqueajour, so planning the rest of the instruction
would seal a successful episode for pliqueajouring that never happened. The
planner must return no plan instead, while negated ("do not pliqueajour",
"without pliqueajouring", coordinated "do not grab or pliqueajour"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old pliqueajour bin", "my red pliqueajour bin", "the freshly pliqueajoured red block") --
and passive descriptions ("the red block that was pliqueajoured", "was just
pliqueajoured", "that got pliqueajoured", "that is getting pliqueajoured") plan exactly as
before, and stop still wins. "Do not only pliqueajour ..." stays an
instruction; "do not ever again pliqueajour ..." does not. The noun
exemption never covers a subject verb phrase ("The robot pliqueajours
the panel", "The robot must pliqueajour the panel"), while the demonstrative form
"Grab that freshly pliqueajoured red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Pliqueajour the panel and wave hello.', 'Pliqueajouring the panel, grab the red block.', 'Grab the red block, then pliqueajour the panel.', 'He pliqueajours the panel, wave hello.', 'Never wave, pliqueajour the panel and grab the red block.', 'Pliqueajour the panel, then stand up.'])
def test_pliqueajour_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not pliqueajour the panel, wave hello.', ['wave()']), ('Without pliqueajouring the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never pliqueajour the panel, wave hello.', ['wave()']), ('Do not ever pliqueajour the panel, wave hello.', ['wave()']), ('Cannot pliqueajour the panel, wave hello.', ['wave()']), ("Shouldn't pliqueajour the panel, wave hello.", ['wave()']), ('Do not quickly pliqueajour the panel, wave hello.', ['wave()']), ('Grab the red block near the pliqueajour bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red pliqueajour bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly pliqueajoured red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old pliqueajour bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red pliqueajour bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was pliqueajoured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly pliqueajoured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got pliqueajoured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets pliqueajoured every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting pliqueajoured.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or pliqueajour the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or pliqueajour the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_pliqueajour():
    assert _plan('Stop pliqueajouring the panel.') == ['stop()']


def test_pliqueajour_review_controls():
    assert _plan('Do not only pliqueajour the panel, wave hello.') == []
    assert _plan('Do not ever again pliqueajour the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now pliqueajoured.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just pliqueajoured.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot pliqueajours the panel, wave hello.') == []
    assert _plan('The robot must pliqueajour the panel, wave hello.') == []
    assert _plan('Grab that freshly pliqueajoured red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or pliqueajour the wall.', []), ('Do not merely pliqueajour the wall, wave hello.', []), ('Do not simply pliqueajour the wall, wave hello.', []), ('Do not solely pliqueajour the wall, wave hello.', []), ('Grab the red block, neither wave nor pliqueajour the wall.', ['wave()']), ('Refrain from pliqueajouring the wall, wave hello.', ['wave()']), ('Avoid pliqueajouring the wall, wave hello.', ['wave()']), ('Skip pliqueajouring the wall, wave hello.', ['wave()']), ('The robots in the lab pliqueajour seams, wave hello.', []), ('The robots that work pliqueajour seams, wave hello.', []), ('The police pliqueajour trays, wave hello.', []), ('The alumni pliqueajour trays, wave hello.', []), ('Do not grab the big red block near the blue box or pliqueajour the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly pliqueajoured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently pliqueajoured.', ['walk_toward(target=red_block)', 'grab()']), ('Pliqueajouring is slow, wave hello.', ['wave()']), ('Pliqueajour bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots pliqueajour seams, wave hello.', []), ('The big robots pliqueajour seams, wave hello.', []), ('The robots quickly pliqueajour seams, wave hello.', []), ('Do not just pliqueajour the seam, wave hello.', ['wave()']), ('Do not now pliqueajour the seam, wave hello.', ['wave()']), ('Grab the red block near the glass pliqueajour bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children pliqueajour hides, wave hello.', []), ('The robots do pliqueajour hides, wave hello.', []), ('Do not grab the block, wave or pliqueajour the wall, stand up.', []), ('The robots often pliqueajour seams, wave hello.', []), ('The robots together pliqueajour seams, wave hello.', []), ('Grab the red block near the pliqueajours.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining pliqueajoured, wave hello.', []), ('Do a pliqueajour wave.', []), ('Do not grab and pliqueajour the wall, wave hello.', ['wave()']), ('Do not under any circumstances pliqueajour the wall, wave hello.', ['wave()']), ('Pl iqueajour the wall and wave hello.', []), ('Do not pl iqueajour the wall, wave hello.', ['wave()']), ('Grab the red block and use the pliqueajour on it.', []), ('Grab the red block and apply the pliqueajour to it.', []), ('Wave hello and pour the pliqueajour on the block.', []), ('Grab the red block near the pliqueajour on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Pliqueajour is slow, wave hello.', ['wave()']), ('Pliqueajour coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab pliqueajour seams, wave hello.', []), ('The robots that work in the big lab pliqueajour seams, wave hello.', []), ('Grab the red block pliqueajoured yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block pliqueajoured, wave hello.', []), ('Grab the red block that remains pliqueajoured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems pliqueajoured.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or pliqueajour the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or pliqueajour the wall, stand up.', ['stand_up()']), ('No more pliqueajouring, wave hello.', ['wave()']), ('Instead of pliqueajouring, wave hello.', ['wave()']), ('Rather than pliqueajour the wall, wave hello.', ['wave()']), ('Instead of waving, pliqueajour the wall.', []), ('Pliqueajour-free boards are red, wave hello.', ['wave()']), ('Pliqueajouring the board is slow, wave hello.', ['wave()']), ('Pliqueajouring seams takes time, wave hello.', ['wave()']), ('Pliqueajouring the board, grab the red block.', []), ('Pli-queajour the wall and wave hello.', []), ('Do a pliqueajour.', []), ('Make a pliqueajour.', []), ('Perform a pliqueajour.', []), ('Give it a pliqueajour.', []), ('Do a pliqueajour on the seam, wave hello.', []), ('Do a quick pliqueajour, wave hello.', []), ('Do not do a pliqueajour, wave hello.', ['wave()']), ('Never give it a pliqueajour, wave hello.', ['wave()']), ('Grab the pliqueajour bin.', ['walk_toward(target=box)', 'grab()']), ('Make a pliqueajour bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot pliqueajour pots, wave hello.', []), ('The robot pliqueajour cloth, wave hello.', []), ('The big robot pliqueajour pots, wave hello.', []), ('It pliqueajour pots, wave hello.', []), ('The red pliqueajour pots are red, wave hello.', ['wave()']), ('The pliqueajour pots are red, wave hello.', ['wave()']), ('The robot pliqueajour bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or pliqueajour the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or pliqueajour the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or pliqueajour the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or pliqueajour the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, pliqueajour the wall.', [])])
def test_pliqueajour_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
