import pytest
import mobile.webview as mod

CASES = [
    ("wvc_token_bridge", (1,)),
    ("wvc_cache_invalidate", (1,)),
    ("wvc_logout_clear", (1,)),
    ("wvc_load_retry", (1,)),
    ("wvc_instance_reuse", (1,)),
    ("wvc_destroy_memory", (1,)),
    ("load_webview", (1,)),
    ("build_webview", (1,)),
    ("render_webview", (1,)),
    ("validate_webview", (1,)),
    ("metrics_webview", (1,)),
    ("audit_webview", (1,)),
    ("fallback_webview", (1,)),
    ("determinism_webview", (1,)),
    ("replay_webview", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
