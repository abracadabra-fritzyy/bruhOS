"""Eglomise instruction must not plan the rest and report success.

No whitelist skill can eglomise, so planning the rest of the instruction
would seal a successful episode for eglomiseing that never happened. The
planner must return no plan instead, while negated ("do not eglomise",
"without eglomiseing", coordinated "do not grab or eglomise"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old eglomise bin", "my red eglomise bin", "the freshly eglomiseed red block") --
and passive descriptions ("the red block that was eglomiseed", "was just
eglomiseed", "that got eglomiseed", "that is getting eglomiseed") plan exactly as
before, and stop still wins. "Do not only eglomise ..." stays an
instruction; "do not ever again eglomise ..." does not. The noun
exemption never covers a subject verb phrase ("The robot eglomises
the panel", "The robot must eglomise the panel"), while the demonstrative form
"Grab that freshly eglomiseed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Eglomise the panel and wave hello.', 'Eglomiseing the panel, grab the red block.', 'Grab the red block, then eglomise the panel.', 'He eglomises the panel, wave hello.', 'Never wave, eglomise the panel and grab the red block.', 'Eglomise the panel, then stand up.'])
def test_eglomise_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not eglomise the panel, wave hello.', ['wave()']), ('Without eglomiseing the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never eglomise the panel, wave hello.', ['wave()']), ('Do not ever eglomise the panel, wave hello.', ['wave()']), ('Cannot eglomise the panel, wave hello.', ['wave()']), ("Shouldn't eglomise the panel, wave hello.", ['wave()']), ('Do not quickly eglomise the panel, wave hello.', ['wave()']), ('Grab the red block near the eglomise bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red eglomise bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly eglomiseed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old eglomise bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red eglomise bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was eglomiseed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly eglomiseed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got eglomiseed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets eglomiseed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting eglomiseed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or eglomise the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or eglomise the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_eglomise():
    assert _plan('Stop eglomiseing the panel.') == ['stop()']


def test_eglomise_review_controls():
    assert _plan('Do not only eglomise the panel, wave hello.') == []
    assert _plan('Do not ever again eglomise the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now eglomiseed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just eglomiseed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot eglomises the panel, wave hello.') == []
    assert _plan('The robot must eglomise the panel, wave hello.') == []
    assert _plan('Grab that freshly eglomiseed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or eglomise the wall.', []), ('Do not merely eglomise the wall, wave hello.', []), ('Do not simply eglomise the wall, wave hello.', []), ('Do not solely eglomise the wall, wave hello.', []), ('Grab the red block, neither wave nor eglomise the wall.', ['wave()']), ('Refrain from eglomiseing the wall, wave hello.', ['wave()']), ('Avoid eglomiseing the wall, wave hello.', ['wave()']), ('Skip eglomiseing the wall, wave hello.', ['wave()']), ('The robots in the lab eglomise seams, wave hello.', []), ('The robots that work eglomise seams, wave hello.', []), ('The police eglomise trays, wave hello.', []), ('The alumni eglomise trays, wave hello.', []), ('Do not grab the big red block near the blue box or eglomise the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly eglomiseed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently eglomiseed.', ['walk_toward(target=red_block)', 'grab()']), ('Eglomiseing is slow, wave hello.', ['wave()']), ('Eglomise bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots eglomise seams, wave hello.', []), ('The big robots eglomise seams, wave hello.', []), ('The robots quickly eglomise seams, wave hello.', []), ('Do not just eglomise the seam, wave hello.', ['wave()']), ('Do not now eglomise the seam, wave hello.', ['wave()']), ('Grab the red block near the glass eglomise bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children eglomise hides, wave hello.', []), ('The robots do eglomise hides, wave hello.', []), ('Do not grab the block, wave or eglomise the wall, stand up.', []), ('The robots often eglomise seams, wave hello.', []), ('The robots together eglomise seams, wave hello.', []), ('Grab the red block near the eglomises.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining eglomiseed, wave hello.', []), ('Do a eglomise wave.', []), ('Do not grab and eglomise the wall, wave hello.', ['wave()']), ('Do not under any circumstances eglomise the wall, wave hello.', ['wave()']), ('Eg lomise the wall and wave hello.', []), ('Do not eg lomise the wall, wave hello.', ['wave()']), ('Grab the red block and use the eglomise on it.', []), ('Grab the red block and apply the eglomise to it.', []), ('Wave hello and pour the eglomise on the block.', []), ('Grab the red block near the eglomise on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Eglomise is slow, wave hello.', ['wave()']), ('Eglomise coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab eglomise seams, wave hello.', []), ('The robots that work in the big lab eglomise seams, wave hello.', []), ('Grab the red block eglomiseed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block eglomiseed, wave hello.', []), ('Grab the red block that remains eglomiseed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems eglomiseed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or eglomise the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or eglomise the wall, stand up.', ['stand_up()']), ('No more eglomiseing, wave hello.', ['wave()']), ('Instead of eglomiseing, wave hello.', ['wave()']), ('Rather than eglomise the wall, wave hello.', ['wave()']), ('Instead of waving, eglomise the wall.', []), ('Eglomise-free boards are red, wave hello.', ['wave()']), ('Eglomiseing the board is slow, wave hello.', ['wave()']), ('Eglomiseing seams takes time, wave hello.', ['wave()']), ('Eglomiseing the board, grab the red block.', []), ('Egl-omise the wall and wave hello.', []), ('Do a eglomise.', []), ('Make a eglomise.', []), ('Perform a eglomise.', []), ('Give it a eglomise.', []), ('Do a eglomise on the seam, wave hello.', []), ('Do a quick eglomise, wave hello.', []), ('Do not do a eglomise, wave hello.', ['wave()']), ('Never give it a eglomise, wave hello.', ['wave()']), ('Grab the eglomise bin.', ['walk_toward(target=box)', 'grab()']), ('Make a eglomise bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot eglomise pots, wave hello.', []), ('The robot eglomise cloth, wave hello.', []), ('The big robot eglomise pots, wave hello.', []), ('It eglomise pots, wave hello.', []), ('The red eglomise pots are red, wave hello.', ['wave()']), ('The eglomise pots are red, wave hello.', ['wave()']), ('The robot eglomise bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or eglomise the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or eglomise the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or eglomise the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or eglomise the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, eglomise the wall.', [])])
def test_eglomise_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
