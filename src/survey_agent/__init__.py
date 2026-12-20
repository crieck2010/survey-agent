"""SurveySuite Field-to-Finish orchestration and audit layer (pure Python, zero UI imports)."""

from __future__ import annotations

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
from survey_agent.hooks import check_license_stub, check_update_stub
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
from survey_agent.units import (
    ALLOWED_LINEAR_UNITS,
    IFT_TO_METERS,
    SFT_TO_METERS,
    convert_linear,
    validate_linear_unit,
)

__version__ = "0.1.0"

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
    "SFT_TO_METERS",
    "RunRecordWriter",
    "SurveyCRSError",
    "SurveyComputationError",
    "SurveyError",
    "SurveyGateError",
    "SurveyInputError",
    "SurveyPolicyError",
    "VerificationStatus",
    "VerifyResult",
    "canonicalize_line",
    "check_license_stub",
    "check_update_stub",
    "compute_line_hash",
    "convert_linear",
    "normalize_nfc",
    "resume_incomplete_run",
    "validate_linear_unit",
    "verify_run_record",
]
