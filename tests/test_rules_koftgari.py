"""Koftgari instruction must not plan the rest and report success.

No whitelist skill can koftgari, so planning the rest of the instruction
would seal a successful episode for koftgariing that never happened. The
planner must return no plan instead, while negated ("do not koftgari",
"without koftgariing", coordinated "do not grab or koftgari"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old koftgari bin", "my red koftgari bin", "the freshly koftgaried red block") --
and passive descriptions ("the red block that was koftgaried", "was just
koftgaried", "that got koftgaried", "that is getting koftgaried") plan exactly as
before, and stop still wins. "Do not only koftgari ..." stays an
instruction; "do not ever again koftgari ..." does not. The noun
exemption never covers a subject verb phrase ("The robot koftgaris
the blade", "The robot must koftgari the blade"), while the demonstrative form
"Grab that freshly koftgaried red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Koftgari the blade and wave hello.', 'Koftgariing the blade, grab the red block.', 'Grab the red block, then koftgari the blade.', 'He koftgaris the blade, wave hello.', 'Never wave, koftgari the blade and grab the red block.', 'Koftgari the blade, then stand up.'])
def test_koftgari_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not koftgari the blade, wave hello.', ['wave()']), ('Without koftgariing the blade, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never koftgari the blade, wave hello.', ['wave()']), ('Do not ever koftgari the blade, wave hello.', ['wave()']), ('Cannot koftgari the blade, wave hello.', ['wave()']), ("Shouldn't koftgari the blade, wave hello.", ['wave()']), ('Do not quickly koftgari the blade, wave hello.', ['wave()']), ('Grab the red block near the koftgari bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red koftgari bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly koftgaried red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old koftgari bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red koftgari bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was koftgaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly koftgaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got koftgaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets koftgaried every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting koftgaried.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or koftgari the blade, stand up.', ['stand_up()']), ('Do not grab the big red block or koftgari the blade, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_koftgari():
    assert _plan('Stop koftgariing the blade.') == ['stop()']


def test_koftgari_review_controls():
    assert _plan('Do not only koftgari the blade, wave hello.') == []
    assert _plan('Do not ever again koftgari the blade, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now koftgaried.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just koftgaried.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot koftgaris the blade, wave hello.') == []
    assert _plan('The robot must koftgari the blade, wave hello.') == []
    assert _plan('Grab that freshly koftgaried red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or koftgari the wall.', []), ('Do not merely koftgari the wall, wave hello.', []), ('Do not simply koftgari the wall, wave hello.', []), ('Do not solely koftgari the wall, wave hello.', []), ('Grab the red block, neither wave nor koftgari the wall.', ['wave()']), ('Refrain from koftgariing the wall, wave hello.', ['wave()']), ('Avoid koftgariing the wall, wave hello.', ['wave()']), ('Skip koftgariing the wall, wave hello.', ['wave()']), ('The robots in the lab koftgari seams, wave hello.', []), ('The robots that work koftgari seams, wave hello.', []), ('The police koftgari trays, wave hello.', []), ('The alumni koftgari trays, wave hello.', []), ('Do not grab the big red block near the blue box or koftgari the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly koftgaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently koftgaried.', ['walk_toward(target=red_block)', 'grab()']), ('Koftgariing is slow, wave hello.', ['wave()']), ('Koftgari bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots koftgari seams, wave hello.', []), ('The big robots koftgari seams, wave hello.', []), ('The robots quickly koftgari seams, wave hello.', []), ('Do not just koftgari the seam, wave hello.', ['wave()']), ('Do not now koftgari the seam, wave hello.', ['wave()']), ('Grab the red block near the glass koftgari bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children koftgari hides, wave hello.', []), ('The robots do koftgari hides, wave hello.', []), ('Do not grab the block, wave or koftgari the wall, stand up.', []), ('The robots often koftgari seams, wave hello.', []), ('The robots together koftgari seams, wave hello.', []), ('Grab the red block near the koftgaris.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining koftgaried, wave hello.', []), ('Do a koftgari wave.', []), ('Do not grab and koftgari the wall, wave hello.', ['wave()']), ('Do not under any circumstances koftgari the wall, wave hello.', ['wave()']), ('Ko ftgari the wall and wave hello.', []), ('Do not ko ftgari the wall, wave hello.', ['wave()']), ('Grab the red block and use the koftgari on it.', []), ('Grab the red block and apply the koftgari to it.', []), ('Wave hello and pour the koftgari on the block.', []), ('Grab the red block near the koftgari on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Koftgari is slow, wave hello.', ['wave()']), ('Koftgari coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab koftgari seams, wave hello.', []), ('The robots that work in the big lab koftgari seams, wave hello.', []), ('Grab the red block koftgaried yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block koftgaried, wave hello.', []), ('Grab the red block that remains koftgaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems koftgaried.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or koftgari the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or koftgari the wall, stand up.', ['stand_up()']), ('No more koftgariing, wave hello.', ['wave()']), ('Instead of koftgariing, wave hello.', ['wave()']), ('Rather than koftgari the wall, wave hello.', ['wave()']), ('Instead of waving, koftgari the wall.', []), ('Koftgari-free boards are red, wave hello.', ['wave()']), ('Koftgariing the board is slow, wave hello.', ['wave()']), ('Koftgariing seams takes time, wave hello.', ['wave()']), ('Koftgariing the board, grab the red block.', []), ('Kof-tgari the wall and wave hello.', []), ('Do a koftgari.', []), ('Make a koftgari.', []), ('Perform a koftgari.', []), ('Give it a koftgari.', []), ('Do a koftgari on the seam, wave hello.', []), ('Do a quick koftgari, wave hello.', []), ('Do not do a koftgari, wave hello.', ['wave()']), ('Never give it a koftgari, wave hello.', ['wave()']), ('Grab the koftgari bin.', ['walk_toward(target=box)', 'grab()']), ('Make a koftgari bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot koftgari pots, wave hello.', []), ('The robot koftgari cloth, wave hello.', []), ('The big robot koftgari pots, wave hello.', []), ('It koftgari pots, wave hello.', []), ('The red koftgari pots are red, wave hello.', ['wave()']), ('The koftgari pots are red, wave hello.', ['wave()']), ('The robot koftgari bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or koftgari the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or koftgari the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or koftgari the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or koftgari the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, koftgari the wall.', [])])
def test_koftgari_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
