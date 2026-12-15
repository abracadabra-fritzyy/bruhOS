"""Silverwork instruction must not plan the rest and report success.

No whitelist skill can silverwork, so planning the rest of the instruction
would seal a successful episode for silverworking that never happened. The
planner must return no plan instead, while negated ("do not silverwork",
"without silverworking", coordinated "do not grab or silverwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old silverwork bin", "my red silverwork bin", "the freshly silverworked red block") --
and passive descriptions ("the red block that was silverworked", "was just
silverworked", "that got silverworked", "that is getting silverworked") plan exactly as
before, and stop still wins. "Do not only silverwork ..." stays an
instruction; "do not ever again silverwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot silverworks
the tray", "The robot must silverwork the tray"), while the demonstrative form
"Grab that freshly silverworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Silverwork the tray and wave hello.', 'Silverworking the tray, grab the red block.', 'Grab the red block, then silverwork the tray.', 'He silverworks the tray, wave hello.', 'Never wave, silverwork the tray and grab the red block.', 'Silverwork the tray, then stand up.'])
def test_silverwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not silverwork the tray, wave hello.', ['wave()']), ('Without silverworking the tray, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never silverwork the tray, wave hello.', ['wave()']), ('Do not ever silverwork the tray, wave hello.', ['wave()']), ('Cannot silverwork the tray, wave hello.', ['wave()']), ("Shouldn't silverwork the tray, wave hello.", ['wave()']), ('Do not quickly silverwork the tray, wave hello.', ['wave()']), ('Grab the red block near the silverwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red silverwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly silverworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old silverwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red silverwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was silverworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly silverworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got silverworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets silverworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting silverworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or silverwork the tray, stand up.', ['stand_up()']), ('Do not grab the big red block or silverwork the tray, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_silverwork():
    assert _plan('Stop silverworking the tray.') == ['stop()']


def test_silverwork_review_controls():
    assert _plan('Do not only silverwork the tray, wave hello.') == []
    assert _plan('Do not ever again silverwork the tray, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now silverworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just silverworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot silverworks the tray, wave hello.') == []
    assert _plan('The robot must silverwork the tray, wave hello.') == []
    assert _plan('Grab that freshly silverworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or silverwork the wall.', []), ('Do not merely silverwork the wall, wave hello.', []), ('Do not simply silverwork the wall, wave hello.', []), ('Do not solely silverwork the wall, wave hello.', []), ('Grab the red block, neither wave nor silverwork the wall.', ['wave()']), ('Refrain from silverworking the wall, wave hello.', ['wave()']), ('Avoid silverworking the wall, wave hello.', ['wave()']), ('Skip silverworking the wall, wave hello.', ['wave()']), ('The robots in the lab silverwork seams, wave hello.', []), ('The robots that work silverwork seams, wave hello.', []), ('The police silverwork trays, wave hello.', []), ('The alumni silverwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or silverwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly silverworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently silverworked.', ['walk_toward(target=red_block)', 'grab()']), ('Silverworking is slow, wave hello.', ['wave()']), ('Silverwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots silverwork seams, wave hello.', []), ('The big robots silverwork seams, wave hello.', []), ('The robots quickly silverwork seams, wave hello.', []), ('Do not just silverwork the seam, wave hello.', ['wave()']), ('Do not now silverwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass silverwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children silverwork hides, wave hello.', []), ('The robots do silverwork hides, wave hello.', []), ('Do not grab the block, wave or silverwork the wall, stand up.', []), ('The robots often silverwork seams, wave hello.', []), ('The robots together silverwork seams, wave hello.', []), ('Grab the red block near the silverworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining silverworked, wave hello.', []), ('Do a silverwork wave.', []), ('Do not grab and silverwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances silverwork the wall, wave hello.', ['wave()']), ('Si lverwork the wall and wave hello.', []), ('Do not si lverwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the silverwork on it.', []), ('Grab the red block and apply the silverwork to it.', []), ('Wave hello and pour the silverwork on the block.', []), ('Grab the red block near the silverwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Silverwork is slow, wave hello.', ['wave()']), ('Silverwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab silverwork seams, wave hello.', []), ('The robots that work in the big lab silverwork seams, wave hello.', []), ('Grab the red block silverworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block silverworked, wave hello.', []), ('Grab the red block that remains silverworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems silverworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or silverwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or silverwork the wall, stand up.', ['stand_up()']), ('No more silverworking, wave hello.', ['wave()']), ('Instead of silverworking, wave hello.', ['wave()']), ('Rather than silverwork the wall, wave hello.', ['wave()']), ('Instead of waving, silverwork the wall.', []), ('Silverwork-free boards are red, wave hello.', ['wave()']), ('Silverworking the board is slow, wave hello.', ['wave()']), ('Silverworking seams takes time, wave hello.', ['wave()']), ('Silverworking the board, grab the red block.', []), ('Sil-verwork the wall and wave hello.', []), ('Do a silverwork.', []), ('Make a silverwork.', []), ('Perform a silverwork.', []), ('Give it a silverwork.', []), ('Do a silverwork on the seam, wave hello.', []), ('Do a quick silverwork, wave hello.', []), ('Do not do a silverwork, wave hello.', ['wave()']), ('Never give it a silverwork, wave hello.', ['wave()']), ('Grab the silverwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a silverwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot silverwork pots, wave hello.', []), ('The robot silverwork cloth, wave hello.', []), ('The big robot silverwork pots, wave hello.', []), ('It silverwork pots, wave hello.', []), ('The red silverwork pots are red, wave hello.', ['wave()']), ('The silverwork pots are red, wave hello.', ['wave()']), ('The robot silverwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or silverwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or silverwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or silverwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or silverwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, silverwork the wall.', [])])
def test_silverwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
