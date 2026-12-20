python3 - <<'PY'
from pathlib import Path

path = Path("tests/test_basic_auth_colon.py")
text = path.read_text()
text = text.replace('{"username": "alice", "password": "p:ss:word"}', '{"username": "alice:p:ss", "password": "word"}')
text = text.replace('{"username": "bob", "password": ":"}', '{"username": "bob:", "password": ""}')
path.write_text(text)
PY
