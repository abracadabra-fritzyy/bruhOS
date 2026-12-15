"""Marquetry instruction must not plan the rest and report success.

No whitelist skill can marquetry, so planning the rest of the instruction
would seal a successful episode for marquetrying that never happened. The
planner must return no plan instead, while negated ("do not marquetry",
"without marquetrying", coordinated "do not grab or marquetry"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old marquetry bin", "my red marquetry bin", "the freshly marquetryed red block") --
and passive descriptions ("the red block that was marquetryed", "was just
marquetryed", "that got marquetryed", "that is getting marquetryed") plan exactly as
before, and stop still wins. "Do not only marquetry ..." stays an
instruction; "do not ever again marquetry ..." does not. The noun
exemption never covers a subject verb phrase ("The robot marquetrys
the panel", "The robot must marquetry the panel"), while the demonstrative form
"Grab that freshly marquetryed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Marquetry the panel and wave hello.', 'Marquetrying the panel, grab the red block.', 'Grab the red block, then marquetry the panel.', 'He marquetrys the panel, wave hello.', 'Never wave, marquetry the panel and grab the red block.', 'Marquetry the panel, then stand up.'])
def test_marquetry_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not marquetry the panel, wave hello.', ['wave()']), ('Without marquetrying the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never marquetry the panel, wave hello.', ['wave()']), ('Do not ever marquetry the panel, wave hello.', ['wave()']), ('Cannot marquetry the panel, wave hello.', ['wave()']), ("Shouldn't marquetry the panel, wave hello.", ['wave()']), ('Do not quickly marquetry the panel, wave hello.', ['wave()']), ('Grab the red block near the marquetry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red marquetry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly marquetryed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old marquetry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red marquetry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was marquetryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly marquetryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got marquetryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets marquetryed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting marquetryed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or marquetry the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or marquetry the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_marquetry():
    assert _plan('Stop marquetrying the panel.') == ['stop()']


def test_marquetry_review_controls():
    assert _plan('Do not only marquetry the panel, wave hello.') == []
    assert _plan('Do not ever again marquetry the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now marquetryed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just marquetryed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot marquetrys the panel, wave hello.') == []
    assert _plan('The robot must marquetry the panel, wave hello.') == []
    assert _plan('Grab that freshly marquetryed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or marquetry the wall.', []), ('Do not merely marquetry the wall, wave hello.', []), ('Do not simply marquetry the wall, wave hello.', []), ('Do not solely marquetry the wall, wave hello.', []), ('Grab the red block, neither wave nor marquetry the wall.', ['wave()']), ('Refrain from marquetrying the wall, wave hello.', ['wave()']), ('Avoid marquetrying the wall, wave hello.', ['wave()']), ('Skip marquetrying the wall, wave hello.', ['wave()']), ('The robots in the lab marquetry seams, wave hello.', []), ('The robots that work marquetry seams, wave hello.', []), ('The police marquetry trays, wave hello.', []), ('The alumni marquetry trays, wave hello.', []), ('Do not grab the big red block near the blue box or marquetry the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly marquetryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently marquetryed.', ['walk_toward(target=red_block)', 'grab()']), ('Marquetrying is slow, wave hello.', ['wave()']), ('Marquetry bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots marquetry seams, wave hello.', []), ('The big robots marquetry seams, wave hello.', []), ('The robots quickly marquetry seams, wave hello.', []), ('Do not just marquetry the seam, wave hello.', ['wave()']), ('Do not now marquetry the seam, wave hello.', ['wave()']), ('Grab the red block near the glass marquetry bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children marquetry hides, wave hello.', []), ('The robots do marquetry hides, wave hello.', []), ('Do not grab the block, wave or marquetry the wall, stand up.', []), ('The robots often marquetry seams, wave hello.', []), ('The robots together marquetry seams, wave hello.', []), ('Grab the red block near the marquetrys.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining marquetryed, wave hello.', []), ('Do a marquetry wave.', []), ('Do not grab and marquetry the wall, wave hello.', ['wave()']), ('Do not under any circumstances marquetry the wall, wave hello.', ['wave()']), ('Ma rquetry the wall and wave hello.', []), ('Do not ma rquetry the wall, wave hello.', ['wave()']), ('Grab the red block and use the marquetry on it.', []), ('Grab the red block and apply the marquetry to it.', []), ('Wave hello and pour the marquetry on the block.', []), ('Grab the red block near the marquetry on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Marquetry is slow, wave hello.', ['wave()']), ('Marquetry coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab marquetry seams, wave hello.', []), ('The robots that work in the big lab marquetry seams, wave hello.', []), ('Grab the red block marquetryed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block marquetryed, wave hello.', []), ('Grab the red block that remains marquetryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems marquetryed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or marquetry the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or marquetry the wall, stand up.', ['stand_up()']), ('No more marquetrying, wave hello.', ['wave()']), ('Instead of marquetrying, wave hello.', ['wave()']), ('Rather than marquetry the wall, wave hello.', ['wave()']), ('Instead of waving, marquetry the wall.', []), ('Marquetry-free boards are red, wave hello.', ['wave()']), ('Marquetrying the board is slow, wave hello.', ['wave()']), ('Marquetrying seams takes time, wave hello.', ['wave()']), ('Marquetrying the board, grab the red block.', []), ('Mar-quetry the wall and wave hello.', []), ('Do a marquetry.', []), ('Make a marquetry.', []), ('Perform a marquetry.', []), ('Give it a marquetry.', []), ('Do a marquetry on the seam, wave hello.', []), ('Do a quick marquetry, wave hello.', []), ('Do not do a marquetry, wave hello.', ['wave()']), ('Never give it a marquetry, wave hello.', ['wave()']), ('Grab the marquetry bin.', ['walk_toward(target=box)', 'grab()']), ('Make a marquetry bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot marquetry pots, wave hello.', []), ('The robot marquetry cloth, wave hello.', []), ('The big robot marquetry pots, wave hello.', []), ('It marquetry pots, wave hello.', []), ('The red marquetry pots are red, wave hello.', ['wave()']), ('The marquetry pots are red, wave hello.', ['wave()']), ('The robot marquetry bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or marquetry the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or marquetry the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or marquetry the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or marquetry the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, marquetry the wall.', [])])
def test_marquetry_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
