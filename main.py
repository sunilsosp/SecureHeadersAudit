import argparse, json
from pathlib import Path
def audit(text):
    headers={}
    for line in text.splitlines():
        if not line.strip() and headers: break
        if ":" in line:
            k,v=line.split(":",1); headers.setdefault(k.strip().lower(),[]).append(v.strip())
    checks={
      "content-security-policy": "Define an appropriate Content-Security-Policy",
      "strict-transport-security": "Enable HSTS for HTTPS-only sites",
      "x-content-type-options": "Set X-Content-Type-Options to nosniff",
      "referrer-policy": "Set an intentional Referrer-Policy"}
    findings=[]
    for key,advice in checks.items():
        if not any(headers.get(key,[])): findings.append({"header":key,"finding":"missing","recommendation":advice})
    if headers.get("x-content-type-options") and "nosniff" not in [v.lower() for v in headers["x-content-type-options"]]:
        findings.append({"header":"x-content-type-options","finding":"unexpected value","recommendation":checks["x-content-type-options"]})
    csp=";".join(headers.get("content-security-policy",[])).lower()
    if "'unsafe-inline'" in csp: findings.append({"header":"content-security-policy","finding":"unsafe-inline present","recommendation":"Review whether a nonce or hash is appropriate"})
    return findings
def main():
    p=argparse.ArgumentParser(); p.add_argument("headers",type=Path); a=p.parse_args()
    print(json.dumps(audit(a.headers.read_text(encoding="utf-8")),indent=2))
if __name__=="__main__": main()
