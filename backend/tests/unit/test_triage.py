from sdc.agent.triage import triage_break
from sdc.models import BreakType
from tests.conftest import FakeLLM, triage_json


def test_valid_json_is_parsed(ssi_break):
    result = triage_break(ssi_break, FakeLLM(triage_json()))
    assert result.break_type is BreakType.SSI_MISMATCH
    assert result.confidence == 0.9


def test_json_wrapped_in_prose_is_extracted(ssi_break):
    result = triage_break(ssi_break, FakeLLM(f"Sure! {triage_json()} Hope that helps."))
    assert result.break_type is BreakType.SSI_MISMATCH


def test_retries_on_invalid_output(ssi_break):
    llm = FakeLLM("not json", triage_json())
    result = triage_break(ssi_break, llm)
    assert result.break_type is BreakType.SSI_MISMATCH
    assert len(llm.prompts) == 2


def test_falls_back_to_escalation_after_retries(ssi_break):
    result = triage_break(ssi_break, FakeLLM("bad", "bad", "bad"), max_retries=2)
    assert result.break_type is BreakType.UNKNOWN
    assert result.confidence == 0.0
