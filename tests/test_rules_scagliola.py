"""Scagliola instruction must not plan the rest and report success.

No whitelist skill can scagliola, so planning the rest of the instruction
would seal a successful episode for scagliolaing that never happened. The
planner must return no plan instead, while negated ("do not scagliola",
"without scagliolaing", coordinated "do not grab or scagliola"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old scagliola bin", "my red scagliola bin", "the freshly scagliolaed red block") --
and passive descriptions ("the red block that was scagliolaed", "was just
scagliolaed", "that got scagliolaed", "that is getting scagliolaed") plan exactly as
before, and stop still wins. "Do not only scagliola ..." stays an
instruction; "do not ever again scagliola ..." does not. The noun
exemption never covers a subject verb phrase ("The robot scagliolas
the panel", "The robot must scagliola the panel"), while the demonstrative form
"Grab that freshly scagliolaed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Scagliola the panel and wave hello.', 'Scagliolaing the panel, grab the red block.', 'Grab the red block, then scagliola the panel.', 'He scagliolas the panel, wave hello.', 'Never wave, scagliola the panel and grab the red block.', 'Scagliola the panel, then stand up.'])
def test_scagliola_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not scagliola the panel, wave hello.', ['wave()']), ('Without scagliolaing the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never scagliola the panel, wave hello.', ['wave()']), ('Do not ever scagliola the panel, wave hello.', ['wave()']), ('Cannot scagliola the panel, wave hello.', ['wave()']), ("Shouldn't scagliola the panel, wave hello.", ['wave()']), ('Do not quickly scagliola the panel, wave hello.', ['wave()']), ('Grab the red block near the scagliola bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red scagliola bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly scagliolaed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old scagliola bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red scagliola bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was scagliolaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly scagliolaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got scagliolaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets scagliolaed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting scagliolaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or scagliola the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or scagliola the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_scagliola():
    assert _plan('Stop scagliolaing the panel.') == ['stop()']


def test_scagliola_review_controls():
    assert _plan('Do not only scagliola the panel, wave hello.') == []
    assert _plan('Do not ever again scagliola the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now scagliolaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just scagliolaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot scagliolas the panel, wave hello.') == []
    assert _plan('The robot must scagliola the panel, wave hello.') == []
    assert _plan('Grab that freshly scagliolaed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or scagliola the wall.', []), ('Do not merely scagliola the wall, wave hello.', []), ('Do not simply scagliola the wall, wave hello.', []), ('Do not solely scagliola the wall, wave hello.', []), ('Grab the red block, neither wave nor scagliola the wall.', ['wave()']), ('Refrain from scagliolaing the wall, wave hello.', ['wave()']), ('Avoid scagliolaing the wall, wave hello.', ['wave()']), ('Skip scagliolaing the wall, wave hello.', ['wave()']), ('The robots in the lab scagliola seams, wave hello.', []), ('The robots that work scagliola seams, wave hello.', []), ('The police scagliola trays, wave hello.', []), ('The alumni scagliola trays, wave hello.', []), ('Do not grab the big red block near the blue box or scagliola the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly scagliolaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently scagliolaed.', ['walk_toward(target=red_block)', 'grab()']), ('Scagliolaing is slow, wave hello.', ['wave()']), ('Scagliola bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots scagliola seams, wave hello.', []), ('The big robots scagliola seams, wave hello.', []), ('The robots quickly scagliola seams, wave hello.', []), ('Do not just scagliola the seam, wave hello.', ['wave()']), ('Do not now scagliola the seam, wave hello.', ['wave()']), ('Grab the red block near the glass scagliola bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children scagliola hides, wave hello.', []), ('The robots do scagliola hides, wave hello.', []), ('Do not grab the block, wave or scagliola the wall, stand up.', []), ('The robots often scagliola seams, wave hello.', []), ('The robots together scagliola seams, wave hello.', []), ('Grab the red block near the scagliolas.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining scagliolaed, wave hello.', []), ('Do a scagliola wave.', []), ('Do not grab and scagliola the wall, wave hello.', ['wave()']), ('Do not under any circumstances scagliola the wall, wave hello.', ['wave()']), ('Sc agliola the wall and wave hello.', []), ('Do not sc agliola the wall, wave hello.', ['wave()']), ('Grab the red block and use the scagliola on it.', []), ('Grab the red block and apply the scagliola to it.', []), ('Wave hello and pour the scagliola on the block.', []), ('Grab the red block near the scagliola on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Scagliola is slow, wave hello.', ['wave()']), ('Scagliola coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab scagliola seams, wave hello.', []), ('The robots that work in the big lab scagliola seams, wave hello.', []), ('Grab the red block scagliolaed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block scagliolaed, wave hello.', []), ('Grab the red block that remains scagliolaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems scagliolaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or scagliola the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or scagliola the wall, stand up.', ['stand_up()']), ('No more scagliolaing, wave hello.', ['wave()']), ('Instead of scagliolaing, wave hello.', ['wave()']), ('Rather than scagliola the wall, wave hello.', ['wave()']), ('Instead of waving, scagliola the wall.', []), ('Scagliola-free boards are red, wave hello.', ['wave()']), ('Scagliolaing the board is slow, wave hello.', ['wave()']), ('Scagliolaing seams takes time, wave hello.', ['wave()']), ('Scagliolaing the board, grab the red block.', []), ('Sca-gliola the wall and wave hello.', []), ('Do a scagliola.', []), ('Make a scagliola.', []), ('Perform a scagliola.', []), ('Give it a scagliola.', []), ('Do a scagliola on the seam, wave hello.', []), ('Do a quick scagliola, wave hello.', []), ('Do not do a scagliola, wave hello.', ['wave()']), ('Never give it a scagliola, wave hello.', ['wave()']), ('Grab the scagliola bin.', ['walk_toward(target=box)', 'grab()']), ('Make a scagliola bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot scagliola pots, wave hello.', []), ('The robot scagliola cloth, wave hello.', []), ('The big robot scagliola pots, wave hello.', []), ('It scagliola pots, wave hello.', []), ('The red scagliola pots are red, wave hello.', ['wave()']), ('The scagliola pots are red, wave hello.', ['wave()']), ('The robot scagliola bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or scagliola the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or scagliola the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or scagliola the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or scagliola the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, scagliola the wall.', [])])
def test_scagliola_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
