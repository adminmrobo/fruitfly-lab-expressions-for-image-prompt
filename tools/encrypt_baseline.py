# -*- coding: utf-8 -*-
"""공통 수위 기준선을 암호화해 admin/baseline.enc.json 으로 저장한다 — 회원님 컴퓨터에서 실행.

    pip install cryptography
    python tools/encrypt_baseline.py admin/baseline_plain.json

- 암호 문구는 실행할 때 화면에서 입력한다(대화창·저장소에 남기지 않음).
- admin/baseline_plain.json(평문)은 커밋하지 않는다(.gitignore에 들어 있음). 암호문만 커밋한다.
- 페이지는 같은 암호 문구로 브라우저 안에서 푼다(PBKDF2-SHA256 250,000회 → AES-256-GCM).
"""
import base64, getpass, json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 250_000
src = sys.argv[1] if len(sys.argv) > 1 else "admin/baseline_plain.json"
plain = open(src, encoding="utf-8").read().encode("utf-8")
json.loads(plain)  # 형식 확인
p1 = getpass.getpass("관리자 암호 문구: ")
p2 = getpass.getpass("한 번 더: ")
if p1 != p2 or len(p1) < 12:
    sys.exit("두 번 입력이 다르거나 12자보다 짧습니다.")
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(p1.encode("utf-8"))
ct = AESGCM(key).encrypt(iv, plain, None)
b = lambda x: base64.b64encode(x).decode()
out = os.path.join(os.path.dirname(os.path.abspath(src)), "baseline.enc.json")
json.dump({"v": 1, "kdf": "PBKDF2-SHA256", "iter": ITER, "salt": b(salt), "iv": b(iv), "ct": b(ct)}, open(out, "w"))
print("→", out, "(이 파일만 커밋)")
