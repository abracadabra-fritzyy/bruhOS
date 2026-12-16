"""Textileart instruction must not plan the rest and report success.

No whitelist skill can textileart, so planning the rest of the instruction
would seal a successful episode for textilearting that never happened. The
planner must return no plan instead, while negated ("do not textileart",
"without textilearting", coordinated "do not grab or textileart"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old textileart bin", "my red textileart bin", "the freshly textilearted red block") --
and passive descriptions ("the red block that was textilearted", "was just
textilearted", "that got textilearted", "that is getting textilearted") plan exactly as
before, and stop still wins. "Do not only textileart ..." stays an
instruction; "do not ever again textileart ..." does not. The noun
exemption never covers a subject verb phrase ("The robot textilearts
the banner", "The robot must textileart the banner"), while the demonstrative form
"Grab that freshly textilearted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Textileart the banner and wave hello.', 'Textilearting the banner, grab the red block.', 'Grab the red block, then textileart the banner.', 'He textilearts the banner, wave hello.', 'Never wave, textileart the banner and grab the red block.', 'Textileart the banner, then stand up.'])
def test_textileart_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not textileart the banner, wave hello.', ['wave()']), ('Without textilearting the banner, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never textileart the banner, wave hello.', ['wave()']), ('Do not ever textileart the banner, wave hello.', ['wave()']), ('Cannot textileart the banner, wave hello.', ['wave()']), ("Shouldn't textileart the banner, wave hello.", ['wave()']), ('Do not quickly textileart the banner, wave hello.', ['wave()']), ('Grab the red block near the textileart bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red textileart bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly textilearted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old textileart bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red textileart bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was textilearted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly textilearted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got textilearted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets textilearted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting textilearted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or textileart the banner, stand up.', ['stand_up()']), ('Do not grab the big red block or textileart the banner, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_textileart():
    assert _plan('Stop textilearting the banner.') == ['stop()']


def test_textileart_review_controls():
    assert _plan('Do not only textileart the banner, wave hello.') == []
    assert _plan('Do not ever again textileart the banner, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now textilearted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just textilearted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot textilearts the banner, wave hello.') == []
    assert _plan('The robot must textileart the banner, wave hello.') == []
    assert _plan('Grab that freshly textilearted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or textileart the wall.', []), ('Do not merely textileart the wall, wave hello.', []), ('Do not simply textileart the wall, wave hello.', []), ('Do not solely textileart the wall, wave hello.', []), ('Grab the red block, neither wave nor textileart the wall.', ['wave()']), ('Refrain from textilearting the wall, wave hello.', ['wave()']), ('Avoid textilearting the wall, wave hello.', ['wave()']), ('Skip textilearting the wall, wave hello.', ['wave()']), ('The robots in the lab textileart seams, wave hello.', []), ('The robots that work textileart seams, wave hello.', []), ('The police textileart trays, wave hello.', []), ('The alumni textileart trays, wave hello.', []), ('Do not grab the big red block near the blue box or textileart the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly textilearted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently textilearted.', ['walk_toward(target=red_block)', 'grab()']), ('Textilearting is slow, wave hello.', ['wave()']), ('Textileart bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots textileart seams, wave hello.', []), ('The big robots textileart seams, wave hello.', []), ('The robots quickly textileart seams, wave hello.', []), ('Do not just textileart the seam, wave hello.', ['wave()']), ('Do not now textileart the seam, wave hello.', ['wave()']), ('Grab the red block near the glass textileart bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children textileart hides, wave hello.', []), ('The robots do textileart hides, wave hello.', []), ('Do not grab the block, wave or textileart the wall, stand up.', []), ('The robots often textileart seams, wave hello.', []), ('The robots together textileart seams, wave hello.', []), ('Grab the red block near the textilearts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining textilearted, wave hello.', []), ('Do a textileart wave.', []), ('Do not grab and textileart the wall, wave hello.', ['wave()']), ('Do not under any circumstances textileart the wall, wave hello.', ['wave()']), ('Te xtileart the wall and wave hello.', []), ('Do not te xtileart the wall, wave hello.', ['wave()']), ('Grab the red block and use the textileart on it.', []), ('Grab the red block and apply the textileart to it.', []), ('Wave hello and pour the textileart on the block.', []), ('Grab the red block near the textileart on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Textileart is slow, wave hello.', ['wave()']), ('Textileart coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab textileart seams, wave hello.', []), ('The robots that work in the big lab textileart seams, wave hello.', []), ('Grab the red block textilearted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block textilearted, wave hello.', []), ('Grab the red block that remains textilearted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems textilearted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or textileart the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or textileart the wall, stand up.', ['stand_up()']), ('No more textilearting, wave hello.', ['wave()']), ('Instead of textilearting, wave hello.', ['wave()']), ('Rather than textileart the wall, wave hello.', ['wave()']), ('Instead of waving, textileart the wall.', []), ('Textileart-free boards are red, wave hello.', ['wave()']), ('Textilearting the board is slow, wave hello.', ['wave()']), ('Textilearting seams takes time, wave hello.', ['wave()']), ('Textilearting the board, grab the red block.', []), ('Tex-tileart the wall and wave hello.', []), ('Do a textileart.', []), ('Make a textileart.', []), ('Perform a textileart.', []), ('Give it a textileart.', []), ('Do a textileart on the seam, wave hello.', []), ('Do a quick textileart, wave hello.', []), ('Do not do a textileart, wave hello.', ['wave()']), ('Never give it a textileart, wave hello.', ['wave()']), ('Grab the textileart bin.', ['walk_toward(target=box)', 'grab()']), ('Make a textileart bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot textileart pots, wave hello.', []), ('The robot textileart cloth, wave hello.', []), ('The big robot textileart pots, wave hello.', []), ('It textileart pots, wave hello.', []), ('The red textileart pots are red, wave hello.', ['wave()']), ('The textileart pots are red, wave hello.', ['wave()']), ('The robot textileart bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or textileart the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or textileart the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or textileart the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or textileart the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, textileart the wall.', [])])
def test_textileart_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
