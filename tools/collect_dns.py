# -*- coding: utf-8 -*-
"""Public-resolver measurement. Real UDP/53 queries, no third-party API, no invented numbers.
Run from repo root:  python3 tools/collect_dns.py
Writes assets/lab/data/measurement-YYYY-MM-DD.json / .csv
"""
import socket, struct, random, time, json, csv, sys
from pathlib import Path
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = Path(__file__).resolve().parent.parent
OUT  = ROOT / 'assets' / 'lab' / 'data'
OUT.mkdir(parents=True, exist_ok=True)

RESOLVERS = [
    ('8.8.8.8',          'Google Public DNS'),
    ('1.1.1.1',          'Cloudflare 1.1.1.1'),
    ('1.0.0.1',          'Cloudflare secondary'),
    ('9.9.9.9',          'Quad9'),
    ('208.67.222.222',   'OpenDNS'),
    ('223.5.5.5',        'AliDNS'),
    ('119.29.29.29',     'DNSPod'),
    ('114.114.114.114',  '114DNS'),
]
DOMAINS = ['example.com','cloudflare.com','wikipedia.org','github.com','python.org',
           'mozilla.org','baidu.com','qq.com','piccalc.com','hub.piccalc.com']
TYPES = {'A':1,'AAAA':28,'MX':15,'TXT':16,'NS':2,'SOA':6,'CNAME':5}
TYPE_BY_NUM = {v:k for k,v in TYPES.items()}
TIMEOUT = 1.6

def build(qname, qtype):
    tid = random.randint(0, 65535)
    head = struct.pack('!HHHHHH', tid, 0x0100, 1, 0, 0, 0)
    q = b''.join(bytes([len(x)]) + x.encode('ascii') for x in qname.split('.')) + b'\x00'
    return head + q + struct.pack('!HH', TYPES[qtype], 1), tid

def read_name(d, off):
    labels, jumped, orig, hops = [], False, off, 0
    while off < len(d):
        b = d[off]
        if b == 0:
            off += 1; break
        if (b & 0xC0) == 0xC0:
            if off + 1 >= len(d): break
            ptr = ((b & 0x3F) << 8) | d[off+1]
            off += 2
            if not jumped: orig = off
            off, jumped, hops = ptr, True, hops + 1
            if hops > 12: break
            continue
        off += 1
        labels.append(d[off:off+b].decode('utf-8', 'replace'))
        off += b
    return '.'.join(labels), (orig if jumped else off)

def rdata(d, off, typ, rdlen):
    end = off + rdlen
    try:
        if typ == 1 and rdlen == 4:  return socket.inet_ntoa(d[off:off+4])
        if typ == 28 and rdlen == 16: return socket.inet_ntop(socket.AF_INET6, d[off:off+16])
        if typ in (2, 5, 12):
            n, _ = read_name(d, off); return n
        if typ == 15:
            pref = struct.unpack('!H', d[off:off+2])[0]
            n, _ = read_name(d, off+2); return '%d %s' % (pref, n)
        if typ == 16:
            parts, p = [], off
            while p < end:
                l = d[p]; p += 1
                parts.append(d[p:p+l].decode('utf-8', 'replace')); p += l
            return ''.join(parts)[:160]
        if typ == 6:
            m, p = read_name(d, off); r, p = read_name(d, p)
            vals = struct.unpack('!IIIII', d[p:p+20])
            return '%s %s serial=%d refresh=%d' % (m, r, vals[0], vals[1])
    except Exception:
        pass
    return d[off:end].hex()[:80]

def parse(resp):
    if len(resp) < 12: return None
    tid, flags, qd, an, ns, ar = struct.unpack('!HHHHHH', resp[:12])
    off = 12
    for _ in range(qd):
        _, off = read_name(resp, off); off += 4
    answers, min_ttl = [], None
    for _ in range(an):
        try:
            _, off = read_name(resp, off)
            typ, cls, ttl, rdlen = struct.unpack('!HHIH', resp[off:off+10])
            off += 10
            val = rdata(resp, off, typ, rdlen)
            off += rdlen
            answers.append({'type': TYPE_BY_NUM.get(typ, str(typ)), 'ttl': ttl, 'value': val})
            if min_ttl is None or ttl < min_ttl: min_ttl = ttl
        except Exception:
            break
    return {'rcode': flags & 0xF, 'truncated': bool(flags & 0x0200),
            'ancount': an, 'answers': answers, 'min_ttl': min_ttl}

def one(ip, name, dom, typ):
    pkt, tid = build(dom, typ)
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.settimeout(TIMEOUT)
    t0 = time.perf_counter()
    try:
        s.sendto(pkt, (ip, 53))
        buf, _ = s.recvfrom(4096)
        ms = round((time.perf_counter() - t0) * 1000, 1)
        p = parse(buf)
        if not p: return {'status':'malformed','rtt_ms':ms}
        p.update({'status':'ok','rtt_ms':ms,'resolver':ip,'resolver_name':name,
                  'domain':dom,'qtype':typ})
        return p
    except socket.timeout:
        return {'status':'timeout','rtt_ms':None,'resolver':ip,'resolver_name':name,
                'domain':dom,'qtype':typ,'answers':[],'ancount':0,'rcode':None,'min_ttl':None}
    except Exception as e:
        return {'status':type(e).__name__,'rtt_ms':None,'resolver':ip,'resolver_name':name,
                'domain':dom,'qtype':typ,'answers':[],'ancount':0,'rcode':None,'min_ttl':None}
    finally:
        s.close()

def main():
    jobs = [(ip, nm, d, t) for ip, nm in RESOLVERS for d in DOMAINS for t in TYPES]
    results = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(one, *j): j for j in jobs}
        done = 0
        for f in as_completed(futs):
            results.append(f.result()); done += 1
            if done % 100 == 0:
                print('  %d/%d' % (done, len(jobs)), file=sys.stderr, flush=True)
    # latency: 3 extra A probes per resolver, median
    lat = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(one, ip, nm, 'example.com', 'A') for ip, nm in RESOLVERS for _ in range(3)]
        lat = [f.result() for f in as_completed(futs)]
    by_ip = {}
    for r in lat:
        if r['rtt_ms'] is not None:
            by_ip.setdefault(r['resolver'], []).append(r['rtt_ms'])
    latency = {}
    for ip, nm in RESOLVERS:
        v = sorted(by_ip.get(ip, []))
        latency[ip] = {'median_ms': round(v[len(v)//2], 1) if v else None,
                       'samples': v, 'probes': 3}
    day = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    meta = {
        'collected_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'date': day,
        'egress_label': __import__('os').environ.get('DNS_EGRESS_LABEL', 'mainland-China'),
        'transport': 'UDP/53',
        'method': 'Plain UDP/53, RD=1, no EDNS0, no DNSSEC validation, one probe per (resolver, domain, type). Latency = median of 3 extra A probes for example.com.',
        'resolvers': [{'ip': ip, 'name': nm} for ip, nm in RESOLVERS],
        'domains': DOMAINS, 'types': list(TYPES),
        'queries': len(jobs), 'latency_probes': len(lat),
        'limitations': [
            'Single egress network, single point in time. Not a global or longitudinal sample.',
            'Plain UDP/53. Resolvers may apply ECS, rate limiting or anycast routing; a different vantage point can return different answers.',
            'Remaining TTL depends on when each resolver last refreshed its cache. It is not the authoritative zone TTL.',
            'TXT/SOA values are truncated for display. No DNSSEC chain validation was performed.',
            'A timeout is recorded as a timeout, not silently dropped or imputed.',
        ],
        'reproduce': 'python3 tools/collect_dns.py',
    }
    payload = {'meta': meta, 'latency': latency, 'results': results}
    jf = OUT / ('measurement-%s.json' % day)
    jf.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding='utf-8')
    cf = OUT / ('measurement-%s.csv' % day)
    with cf.open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['resolver','resolver_name','domain','qtype','status','rtt_ms','rcode','ancount','min_ttl','first_value'])
        for r in results:
            w.writerow([r['resolver'], r['resolver_name'], r['domain'], r['qtype'], r['status'],
                        r['rtt_ms'], r.get('rcode'), r['ancount'], r.get('min_ttl'),
                        (r['answers'][0]['value'] if r.get('answers') else '')])
    ok = sum(1 for r in results if r['status']=='ok')
    print('queries=%d ok=%d timeout=%d other=%d  elapsed=%.1fs' % (
        len(results), ok, sum(1 for r in results if r['status']=='timeout'),
        len(results)-ok-sum(1 for r in results if r['status']=='timeout'), time.time()-t0))
    print('json:', jf, jf.stat().st_size, 'bytes')
    print('csv :', cf, cf.stat().st_size, 'bytes')
    for ip, nm in RESOLVERS:
        print('  %-16s %-22s median=%s ms  ok=%d/%d' % (
            ip, nm, latency[ip]['median_ms'],
            sum(1 for r in results if r['resolver']==ip and r['status']=='ok'),
            len(DOMAINS)*len(TYPES)))

if __name__ == '__main__':
    main()
