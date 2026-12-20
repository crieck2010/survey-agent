"""SurveySuite Field-to-Finish orchestration and audit layer (pure Python, zero UI imports)."""

from __future__ import annotations

from survey_agent.checklists import (
    load_checklist,
    run_checklist_on_plat,
    run_standards_check,
    validate_t3_items,
)
from survey_agent.control_reports import ingest_and_verify_control_reports
from survey_agent.errors import (
    ALL_ERROR_CODES,
    BLOCKING_QC_FLAGS,
    ERROR_CODE_REGISTRY,
    SurveyComputationError,
    SurveyCRSError,
    SurveyError,
    SurveyGateError,
    SurveyInputError,
    SurveyPolicyError,
    VerificationStatus,
)
from survey_agent.eval_harness import (
    evaluate_t1_fixtures,
    evaluate_t2_fixtures,
    evaluate_t3_fixtures,
    evaluate_t4_fixtures,
    run_eval,
    score_t3_pair,
)
from survey_agent.hooks import check_license_stub, check_update_stub
from survey_agent.providers import (
    LlamaCppProvider,
    ModelProvider,
    OllamaProvider,
    assert_loopback_endpoint,
    hash_gguf_file,
    validate_project_cloud_policy,
)
from survey_agent.qc import classify_severity, run_source_diff
from survey_agent.run_record import (
    ENVELOPE_FIELDS,
    EVENT_TYPES,
    GENESIS_HASH,
    RunRecordWriter,
    VerifyResult,
    canonicalize_line,
    compute_line_hash,
    normalize_nfc,
    resume_incomplete_run,
    verify_run_record,
)
from survey_agent.tasks import (
    detect_prompt_injection,
    reject_agent_geometry_write,
    run_t1_record_parse,
    run_t2_record_compare,
    validate_t1_output,
    validate_t2_output,
    validate_t6_narrative_tokens,
)
from survey_agent.units import (
    ALLOWED_LINEAR_UNITS,
    IFT_TO_METERS,
    SFT_TO_METERS,
    convert_linear,
    validate_linear_unit,
)

__version__ = "0.3.0"

__all__ = [
    "__version__",
    "ALL_ERROR_CODES",
    "ALLOWED_LINEAR_UNITS",
    "BLOCKING_QC_FLAGS",
    "ENVELOPE_FIELDS",
    "ERROR_CODE_REGISTRY",
    "EVENT_TYPES",
    "GENESIS_HASH",
    "IFT_TO_METERS",
    "LlamaCppProvider",
    "ModelProvider",
    "OllamaProvider",
    "RunRecordWriter",
    "SFT_TO_METERS",
    "SurveyCRSError",
    "SurveyComputationError",
    "SurveyError",
    "SurveyGateError",
    "SurveyInputError",
    "SurveyPolicyError",
    "VerificationStatus",
    "VerifyResult",
    "assert_loopback_endpoint",
    "canonicalize_line",
    "check_license_stub",
    "check_update_stub",
    "classify_severity",
    "compute_line_hash",
    "convert_linear",
    "detect_prompt_injection",
    "evaluate_t1_fixtures",
    "evaluate_t2_fixtures",
    "evaluate_t3_fixtures",
    "evaluate_t4_fixtures",
    "hash_gguf_file",
    "ingest_and_verify_control_reports",
    "load_checklist",
    "normalize_nfc",
    "reject_agent_geometry_write",
    "resume_incomplete_run",
    "run_checklist_on_plat",
    "run_eval",
    "run_source_diff",
    "run_standards_check",
    "run_t1_record_parse",
    "run_t2_record_compare",
    "score_t3_pair",
    "validate_linear_unit",
    "validate_project_cloud_policy",
    "validate_t1_output",
    "validate_t2_output",
    "validate_t3_items",
    "validate_t6_narrative_tokens",
    "verify_run_record",
]
