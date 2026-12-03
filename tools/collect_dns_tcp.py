#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v1.26 · 同一进程、同一时刻、同一出口下的 UDP/53 与 TCP/53 对照采集。

只查询 wikipedia.org 的 5 种非 A 记录类型（MX/TXT/NS/CNAME/SOA），
因为 v1.24 的 24 条「应答里没有所查类型」全部落在这个域名上。
输出逐行 CSV + 含完整元信息的 JSON，供 /lab/type-mismatch/ 引用。
不重试、不补值、不把超时改写成成功；每一行都是真实发出的那一次查询。
"""
import csv, json, os, random, socket, struct, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

RESOLVERS = [
    ("8.8.8.8", "Google Public DNS"),
    ("1.1.1.1", "Cloudflare"),
    ("1.0.0.1", "Cloudflare secondary"),
    ("9.9.9.9", "Quad9"),
    ("208.67.222.222", "OpenDNS"),
    ("223.5.5.5", "AliDNS"),
    ("119.29.29.29", "DNSPod"),
    ("114.114.114.114", "114DNS"),
]
DOMAIN = "wikipedia.org"
QTYPES = {"MX": 15, "TXT": 16, "NS": 2, "CNAME": 5, "SOA": 6}
TYPE_NAMES = {1: "A", 2: "NS", 5: "CNAME", 6: "SOA", 15: "MX", 16: "TXT", 28: "AAAA", 33: "SRV", 257: "CAA"}
TIMEOUT = 1.6

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "lab", "data")
STAMP = datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=8))).strftime("%Y-%m-%d")


def build_query(qname, qtype):
    qid = random.getrandbits(16) & 0xFFFF
    head = struct.pack("!HHHHHH", qid, 0x0100, 1, 0, 0, 0)
    parts = qname.split(".")
    q = b"".join(bytes([len(p)]) + p.encode("ascii") for p in parts) + b"\x00"
    return qid, head + q + struct.pack("!HH", qtype, 1)


def skip_name(data, off):
    while off < len(data):
        n = data[off]
        if n == 0:
            return off + 1
        if n & 0xC0 == 0xC0:
            return off + 2
        off += 1 + n
    return off


def parse_response(data):
    if len(data) < 12:
        return {"rcode": -1, "ancount": 0, "types": [], "first_value": ""}
    _id, flags, qd, an, _ns, _ar = struct.unpack("!HHHHHH", data[:12])
    off = 12
    for _ in range(qd):
        off = skip_name(data, off) + 4
    types, first = [], ""
    for _ in range(an):
        if off + 10 > len(data):
            break
        off = skip_name(data, off)
        rtype, rclass, _ttl, rdlen = struct.unpack("!HHIH", data[off:off + 10])
        off += 10
        rdata = data[off:off + rdlen]
        off += rdlen
        types.append(TYPE_NAMES.get(rtype, str(rtype)))
        if not first:
            if rtype == 1 and len(rdata) == 4:
                first = ".".join(str(b) for b in rdata)
            elif rtype in (2, 5, 6, 15) and rdata:
                first = rdata[:60].hex()
            else:
                first = rdata[:60].decode("latin-1", "replace")
    return {"rcode": flags & 0xF, "ancount": an, "types": types, "first_value": first}


def udp_query(ip, qname, qtype):
    _qid, packet = build_query(qname, qtype)
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(TIMEOUT)
    t0 = time.monotonic()
    try:
        s.sendto(packet, (ip, 53))
        data, _ = s.recvfrom(4096)
        rtt = round((time.monotonic() - t0) * 1000, 1)
        return "ok", rtt, parse_response(data)
    except socket.timeout:
        return "timeout", round((time.monotonic() - t0) * 1000, 1), None
    except OSError as e:
        return "error:" + type(e).__name__, round((time.monotonic() - t0) * 1000, 1), None
    finally:
        s.close()


def tcp_query(ip, qname, qtype):
    _qid, packet = build_query(qname, qtype)
    t0 = time.monotonic()
    try:
        s = socket.create_connection((ip, 53), timeout=TIMEOUT)
        s.settimeout(TIMEOUT)
        s.sendall(struct.pack("!H", len(packet)) + packet)
        hdr = s.recv(2)
        if len(hdr) < 2:
            raise OSError("short length header")
        need = struct.unpack("!H", hdr)[0]
        buf = b""
        while len(buf) < need:
            chunk = s.recv(need - len(buf))
            if not chunk:
                break
            buf += chunk
        s.close()
        return "ok", round((time.monotonic() - t0) * 1000, 1), parse_response(buf)
    except socket.timeout:
        return "timeout", round((time.monotonic() - t0) * 1000, 1), None
    except OSError as e:
        return "error:" + type(e).__name__, round((time.monotonic() - t0) * 1000, 1), None


def one(job):
    transport, ip, name, qname, qtype_label, qtype_code = job
    fn = udp_query if transport == "udp" else tcp_query
    status, rtt, parsed = fn(ip, qname, qtype_code)
    types = parsed["types"] if parsed else []
    wanted = qtype_label
    match = ("match" if wanted in types else "no-requested-type") if status == "ok" else status
    return {
        "transport": transport,
        "resolver": ip,
        "resolver_name": name,
        "domain": qname,
        "qtype": qtype_label,
        "status": status,
        "rtt_ms": rtt,
        "rcode": parsed["rcode"] if parsed else "",
        "ancount": parsed["ancount"] if parsed else "",
        "answer_types": ",".join(types),
        "first_value": parsed["first_value"] if parsed else "",
        "requested_type_present": match,
    }


def main():
    jobs = []
    for transport in ("udp", "tcp"):
        for ip, name in RESOLVERS:
            for label, code in QTYPES.items():
                jobs.append((transport, ip, name, DOMAIN, label, code))
    with ThreadPoolExecutor(max_workers=12) as ex:
        rows = list(ex.map(one, jobs))
    os.makedirs(OUT_DIR, exist_ok=True)
    csv_path = os.path.join(OUT_DIR, "tcp-control-%s.csv" % STAMP)
    json_path = os.path.join(OUT_DIR, "tcp-control-%s.json" % STAMP)
    cols = ["transport", "resolver", "resolver_name", "domain", "qtype", "status",
            "rtt_ms", "rcode", "ancount", "answer_types", "first_value", "requested_type_present"]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    payload = {
        "collected_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "egress": "single build sandbox, same process and same wall-clock window for both transports",
        "protocol": "plain DNS over UDP/53 and TCP/53, no EDNS0, no DNSSEC, no retry",
        "domain": DOMAIN,
        "qtypes": list(QTYPES),
        "note": "This control is a same-egress transport comparison, NOT an overseas vantage point. It cannot establish a cause for unexpected answers.",
        "rows": rows,
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    for t in ("udp", "tcp"):
        part = [r for r in rows if r["transport"] == t]
        ok = [r for r in part if r["status"] == "ok"]
        match = [r for r in ok if r["requested_type_present"] == "match"]
        print(t, "queries", len(part), "ok", len(ok), "match", len(match),
              "no-requested-type", len(ok) - len(match), "timeouts", sum(1 for r in part if r["status"] == "timeout"))
    print("written", csv_path, json_path)


if __name__ == "__main__":
    main()
