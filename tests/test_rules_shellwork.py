"""Shellwork instruction must not plan the rest and report success.

No whitelist skill can shellwork, so planning the rest of the instruction
would seal a successful episode for shellworking that never happened. The
planner must return no plan instead, while negated ("do not shellwork",
"without shellworking", coordinated "do not grab or shellwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old shellwork bin", "my red shellwork bin", "the freshly shellworked red block") --
and passive descriptions ("the red block that was shellworked", "was just
shellworked", "that got shellworked", "that is getting shellworked") plan exactly as
before, and stop still wins. "Do not only shellwork ..." stays an
instruction; "do not ever again shellwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot shellworks
the frame", "The robot must shellwork the frame"), while the demonstrative form
"Grab that freshly shellworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Shellwork the frame and wave hello.', 'Shellworking the frame, grab the red block.', 'Grab the red block, then shellwork the frame.', 'He shellworks the frame, wave hello.', 'Never wave, shellwork the frame and grab the red block.', 'Shellwork the frame, then stand up.'])
def test_shellwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not shellwork the frame, wave hello.', ['wave()']), ('Without shellworking the frame, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never shellwork the frame, wave hello.', ['wave()']), ('Do not ever shellwork the frame, wave hello.', ['wave()']), ('Cannot shellwork the frame, wave hello.', ['wave()']), ("Shouldn't shellwork the frame, wave hello.", ['wave()']), ('Do not quickly shellwork the frame, wave hello.', ['wave()']), ('Grab the red block near the shellwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shellwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly shellworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old shellwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red shellwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was shellworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly shellworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got shellworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets shellworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting shellworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or shellwork the frame, stand up.', ['stand_up()']), ('Do not grab the big red block or shellwork the frame, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_shellwork():
    assert _plan('Stop shellworking the frame.') == ['stop()']


def test_shellwork_review_controls():
    assert _plan('Do not only shellwork the frame, wave hello.') == []
    assert _plan('Do not ever again shellwork the frame, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now shellworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just shellworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot shellworks the frame, wave hello.') == []
    assert _plan('The robot must shellwork the frame, wave hello.') == []
    assert _plan('Grab that freshly shellworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or shellwork the wall.', []), ('Do not merely shellwork the wall, wave hello.', []), ('Do not simply shellwork the wall, wave hello.', []), ('Do not solely shellwork the wall, wave hello.', []), ('Grab the red block, neither wave nor shellwork the wall.', ['wave()']), ('Refrain from shellworking the wall, wave hello.', ['wave()']), ('Avoid shellworking the wall, wave hello.', ['wave()']), ('Skip shellworking the wall, wave hello.', ['wave()']), ('The robots in the lab shellwork seams, wave hello.', []), ('The robots that work shellwork seams, wave hello.', []), ('The police shellwork trays, wave hello.', []), ('The alumni shellwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or shellwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly shellworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently shellworked.', ['walk_toward(target=red_block)', 'grab()']), ('Shellworking is slow, wave hello.', ['wave()']), ('Shellwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots shellwork seams, wave hello.', []), ('The big robots shellwork seams, wave hello.', []), ('The robots quickly shellwork seams, wave hello.', []), ('Do not just shellwork the seam, wave hello.', ['wave()']), ('Do not now shellwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass shellwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children shellwork hides, wave hello.', []), ('The robots do shellwork hides, wave hello.', []), ('Do not grab the block, wave or shellwork the wall, stand up.', []), ('The robots often shellwork seams, wave hello.', []), ('The robots together shellwork seams, wave hello.', []), ('Grab the red block near the shellworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining shellworked, wave hello.', []), ('Do a shellwork wave.', []), ('Do not grab and shellwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances shellwork the wall, wave hello.', ['wave()']), ('Sh ellwork the wall and wave hello.', []), ('Do not sh ellwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the shellwork on it.', []), ('Grab the red block and apply the shellwork to it.', []), ('Wave hello and pour the shellwork on the block.', []), ('Grab the red block near the shellwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Shellwork is slow, wave hello.', ['wave()']), ('Shellwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab shellwork seams, wave hello.', []), ('The robots that work in the big lab shellwork seams, wave hello.', []), ('Grab the red block shellworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block shellworked, wave hello.', []), ('Grab the red block that remains shellworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems shellworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or shellwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or shellwork the wall, stand up.', ['stand_up()']), ('No more shellworking, wave hello.', ['wave()']), ('Instead of shellworking, wave hello.', ['wave()']), ('Rather than shellwork the wall, wave hello.', ['wave()']), ('Instead of waving, shellwork the wall.', []), ('Shellwork-free boards are red, wave hello.', ['wave()']), ('Shellworking the board is slow, wave hello.', ['wave()']), ('Shellworking seams takes time, wave hello.', ['wave()']), ('Shellworking the board, grab the red block.', []), ('She-llwork the wall and wave hello.', []), ('Do a shellwork.', []), ('Make a shellwork.', []), ('Perform a shellwork.', []), ('Give it a shellwork.', []), ('Do a shellwork on the seam, wave hello.', []), ('Do a quick shellwork, wave hello.', []), ('Do not do a shellwork, wave hello.', ['wave()']), ('Never give it a shellwork, wave hello.', ['wave()']), ('Grab the shellwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a shellwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot shellwork pots, wave hello.', []), ('The robot shellwork cloth, wave hello.', []), ('The big robot shellwork pots, wave hello.', []), ('It shellwork pots, wave hello.', []), ('The red shellwork pots are red, wave hello.', ['wave()']), ('The shellwork pots are red, wave hello.', ['wave()']), ('The robot shellwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or shellwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or shellwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or shellwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or shellwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, shellwork the wall.', [])])
def test_shellwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
