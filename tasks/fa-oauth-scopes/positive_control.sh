cat > tests/conftest.py <<'PY'
import functools

import fastapi.security.oauth2 as oauth2

_original_init = oauth2.OAuth2PasswordRequestForm.__init__


@functools.wraps(_original_init)
def _patched_init(self, *args, **kwargs):
    _original_init(self, *args, **kwargs)
    self.scopes = " ".join(self.scopes).split()


oauth2.OAuth2PasswordRequestForm.__init__ = _patched_init
PY
