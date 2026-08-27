"""선택한 요청 필드로 결정적 캐시 키가 만들어지는 과정을 표시. / Show how selected request fields produce a deterministic cache key."""

import argparse
import hashlib
import json
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

def build_key(url, method="GET", headers=None):
    parts = urlsplit(url)
    normalized_url = urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path or "/",
                                 urlencode(sorted(parse_qsl(parts.query, keep_blank_values=True))), ""))
    material = {"method": method.upper(), "url": normalized_url,
                "headers": dict(sorted((headers or {}).items()))}
    encoded = json.dumps(material, sort_keys=True, separators=(",", ":")).encode()
    return material, hashlib.sha256(encoded).hexdigest()

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--method", default="GET")
    parser.add_argument("--header", action="append", default=[])
    args = parser.parse_args(argv)
    headers = dict(item.split("=", 1) for item in args.header)
    material, digest = build_key(args.url, args.method, headers)
    print(json.dumps(material, indent=2))
    print(digest)

if __name__ == "__main__":
    main()
