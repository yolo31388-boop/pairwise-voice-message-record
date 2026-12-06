import pytest
import mobile.voicerec as mod

CASES = [
    ("vor_start_immediate", (1,)),
    ("vor_duration_cap", (1,)),
    ("vor_slide_cancel", (1,)),
    ("vor_focus_interrupt", (1,)),
    ("vor_waveform_session", (1,)),
    ("vor_file_complete", (1,)),
    ("load_voicerec", (1,)),
    ("build_voicerec", (1,)),
    ("render_voicerec", (1,)),
    ("validate_voicerec", (1,)),
    ("metrics_voicerec", (1,)),
    ("audit_voicerec", (1,)),
    ("fallback_voicerec", (1,)),
    ("determinism_voicerec", (1,)),
    ("replay_voicerec", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
