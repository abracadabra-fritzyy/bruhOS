"""Paginate instruction must not plan the rest and report success.

No whitelist skill can paginate, so planning the rest of the instruction
would seal a successful episode for paginating that never happened. The
planner must return no plan instead, while negated ("do not paginate",
"without paginating", coordinated "do not grab or paginate"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old paginate bin", "my red paginate bin", "the freshly paginated red block") --
and passive descriptions ("the red block that was paginated", "was just
paginated", "that got paginated", "that is getting paginated") plan exactly as
before, and stop still wins. "Do not only paginate ..." stays an
instruction; "do not ever again paginate ..." does not. The noun
exemption never covers a subject verb phrase ("The robot paginates
the report", "The robot must paginate the report"), while the demonstrative form
"Grab that freshly paginated red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Paginate the report and wave hello.', 'Paginating the report, grab the red block.', 'Grab the red block, then paginate the report.', 'He paginates the report, wave hello.', 'Never wave, paginate the report and grab the red block.', 'Paginate the report, then stand up.'])
def test_paginate_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not paginate the report, wave hello.', ['wave()']), ('Without paginating the report, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never paginate the report, wave hello.', ['wave()']), ('Do not ever paginate the report, wave hello.', ['wave()']), ('Cannot paginate the report, wave hello.', ['wave()']), ("Shouldn't paginate the report, wave hello.", ['wave()']), ('Do not quickly paginate the report, wave hello.', ['wave()']), ('Grab the red block near the paginate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red paginate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly paginated red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old paginate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red paginate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was paginated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly paginated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got paginated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets paginated every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting paginated.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or paginate the report, stand up.', ['stand_up()']), ('Do not grab the big red block or paginate the report, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_paginate():
    assert _plan('Stop paginating the report.') == ['stop()']


def test_paginate_review_controls():
    assert _plan('Do not only paginate the report, wave hello.') == []
    assert _plan('Do not ever again paginate the report, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now paginated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just paginated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot paginates the report, wave hello.') == []
    assert _plan('The robot must paginate the report, wave hello.') == []
    assert _plan('Grab that freshly paginated red block.') == ['walk_toward(target=red_block)', 'grab()']
