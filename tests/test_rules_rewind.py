"""Rewind instruction must not plan the rest and report success.

No whitelist skill can rewind, so planning the rest of the instruction
would seal a successful episode for rewinding that never happened. The
planner must return no plan instead, while negated ("do not rewind",
"without rewinding") and noun/adjective uses -- including modified ones
("the red rewind bin", "the freshly rewound red block") -- plan exactly
as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Rewind the tape and wave hello.', 'Rewinding the tape, grab the red block.', 'Grab the red block, then rewind the tape.', 'He rewinds the tape, wave hello.', 'Never wave, rewind the tape and grab the red block.', 'Rewind the tape, then stand up.'])
def test_rewind_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not rewind the tape, wave hello.', ['wave()']), ('Without rewinding the tape, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never rewind the tape, wave hello.', ['wave()']), ('Do not ever rewind the tape, wave hello.', ['wave()']), ('Cannot rewind the tape, wave hello.', ['wave()']), ("Shouldn't rewind the tape, wave hello.", ['wave()']), ('Do not quickly rewind the tape, wave hello.', ['wave()']), ('Grab the red block near the rewind bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red rewind bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly rewound red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was rewound.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly rewound.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new rewind bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_rewind():
    assert _plan('Stop rewinding the tape.') == ['stop()']
