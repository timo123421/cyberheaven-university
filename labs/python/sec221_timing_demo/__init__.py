"""SEC-221 Constant-Time vs Early-Exit Byte-Compare Timing-Leak Lab."""

from .timing_demo import (
    WelchTimingResult,
    branchless_xor_compare,
    early_exit_compare,
    hmac_compare_digest_safe,
    measure_timing_leakage,
    welch_t_test,
)

__all__ = [
    "WelchTimingResult",
    "branchless_xor_compare",
    "early_exit_compare",
    "hmac_compare_digest_safe",
    "measure_timing_leakage",
    "welch_t_test",
]
