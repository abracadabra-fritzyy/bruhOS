"""Fumage instruction must not plan the rest and report success.

No whitelist skill can fumage, so planning the rest of the instruction
would seal a successful episode for fumageing that never happened. The
planner must return no plan instead, while negated ("do not fumage",
"without fumageing", coordinated "do not grab or fumage"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old fumage bin", "my red fumage bin", "the freshly fumageed red block") --
and passive descriptions ("the red block that was fumageed", "was just
fumageed", "that got fumageed", "that is getting fumageed") plan exactly as
before, and stop still wins. "Do not only fumage ..." stays an
instruction; "do not ever again fumage ..." does not. The noun
exemption never covers a subject verb phrase ("The robot fumages
the sheet", "The robot must fumage the sheet"), while the demonstrative form
"Grab that freshly fumageed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Fumage the sheet and wave hello.', 'Fumageing the sheet, grab the red block.', 'Grab the red block, then fumage the sheet.', 'He fumages the sheet, wave hello.', 'Never wave, fumage the sheet and grab the red block.', 'Fumage the sheet, then stand up.'])
def test_fumage_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not fumage the sheet, wave hello.', ['wave()']), ('Without fumageing the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never fumage the sheet, wave hello.', ['wave()']), ('Do not ever fumage the sheet, wave hello.', ['wave()']), ('Cannot fumage the sheet, wave hello.', ['wave()']), ("Shouldn't fumage the sheet, wave hello.", ['wave()']), ('Do not quickly fumage the sheet, wave hello.', ['wave()']), ('Grab the red block near the fumage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red fumage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly fumageed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old fumage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red fumage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was fumageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly fumageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got fumageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets fumageed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting fumageed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or fumage the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or fumage the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_fumage():
    assert _plan('Stop fumageing the sheet.') == ['stop()']


def test_fumage_review_controls():
    assert _plan('Do not only fumage the sheet, wave hello.') == []
    assert _plan('Do not ever again fumage the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now fumageed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just fumageed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot fumages the sheet, wave hello.') == []
    assert _plan('The robot must fumage the sheet, wave hello.') == []
    assert _plan('Grab that freshly fumageed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or fumage the wall.', []), ('Do not merely fumage the wall, wave hello.', []), ('Do not simply fumage the wall, wave hello.', []), ('Do not solely fumage the wall, wave hello.', []), ('Grab the red block, neither wave nor fumage the wall.', ['wave()']), ('Refrain from fumageing the wall, wave hello.', ['wave()']), ('Avoid fumageing the wall, wave hello.', ['wave()']), ('Skip fumageing the wall, wave hello.', ['wave()']), ('The robots in the lab fumage seams, wave hello.', []), ('The robots that work fumage seams, wave hello.', []), ('The police fumage trays, wave hello.', []), ('The alumni fumage trays, wave hello.', []), ('Do not grab the big red block near the blue box or fumage the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly fumageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently fumageed.', ['walk_toward(target=red_block)', 'grab()']), ('Fumageing is slow, wave hello.', ['wave()']), ('Fumage bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots fumage seams, wave hello.', []), ('The big robots fumage seams, wave hello.', []), ('The robots quickly fumage seams, wave hello.', []), ('Do not just fumage the seam, wave hello.', ['wave()']), ('Do not now fumage the seam, wave hello.', ['wave()']), ('Grab the red block near the glass fumage bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children fumage hides, wave hello.', []), ('The robots do fumage hides, wave hello.', []), ('Do not grab the block, wave or fumage the wall, stand up.', []), ('The robots often fumage seams, wave hello.', []), ('The robots together fumage seams, wave hello.', []), ('Grab the red block near the fumages.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining fumageed, wave hello.', []), ('Do a fumage wave.', []), ('Do not grab and fumage the wall, wave hello.', ['wave()']), ('Do not under any circumstances fumage the wall, wave hello.', ['wave()']), ('Fu mage the wall and wave hello.', []), ('Do not fu mage the wall, wave hello.', ['wave()']), ('Grab the red block and use the fumage on it.', []), ('Grab the red block and apply the fumage to it.', []), ('Wave hello and pour the fumage on the block.', []), ('Grab the red block near the fumage on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Fumage is slow, wave hello.', ['wave()']), ('Fumage coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab fumage seams, wave hello.', []), ('The robots that work in the big lab fumage seams, wave hello.', []), ('Grab the red block fumageed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block fumageed, wave hello.', []), ('Grab the red block that remains fumageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems fumageed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or fumage the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or fumage the wall, stand up.', ['stand_up()']), ('No more fumageing, wave hello.', ['wave()']), ('Instead of fumageing, wave hello.', ['wave()']), ('Rather than fumage the wall, wave hello.', ['wave()']), ('Instead of waving, fumage the wall.', []), ('Fumage-free boards are red, wave hello.', ['wave()']), ('Fumageing the board is slow, wave hello.', ['wave()']), ('Fumageing seams takes time, wave hello.', ['wave()']), ('Fumageing the board, grab the red block.', []), ('Fum-age the wall and wave hello.', []), ('Do a fumage.', []), ('Make a fumage.', []), ('Perform a fumage.', []), ('Give it a fumage.', []), ('Do a fumage on the seam, wave hello.', []), ('Do a quick fumage, wave hello.', []), ('Do not do a fumage, wave hello.', ['wave()']), ('Never give it a fumage, wave hello.', ['wave()']), ('Grab the fumage bin.', ['walk_toward(target=box)', 'grab()']), ('Make a fumage bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot fumage pots, wave hello.', []), ('The robot fumage cloth, wave hello.', []), ('The big robot fumage pots, wave hello.', []), ('It fumage pots, wave hello.', []), ('The red fumage pots are red, wave hello.', ['wave()']), ('The fumage pots are red, wave hello.', ['wave()']), ('The robot fumage bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or fumage the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or fumage the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or fumage the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or fumage the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, fumage the wall.', [])])
def test_fumage_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
