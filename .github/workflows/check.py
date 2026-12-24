#!/usr/bin/env python3
"""Ask the shield's servers the way phones do and exit 1 if anything is wrong.

  check.py                     every address dns.trysilex.com points to
  check.py --ip 1.2.3.4        one server, before it is in DNS
  check.py --host silex-dns.fly.dev   by its Fly name, before ours points there
Needs only python3 and a curl with HTTP/2.
"""
import argparse, socket, ssl, struct, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

HOST = "dns.trysilex.com"
BLOCKED = ("bet365.com stake.com pokerstars.com unibet.com betsson.com leovegas.com 1xbet.com draftkings.com "
           "fanduel.com roobet.com svenskaspel.se tipico.de www.betano.bet.br caliente.mx boatrace.jp").split()
OPEN = ("apple.com google.com youtube.com wikipedia.org instagram.com reddit.com paypal.com "
        "gamblersanonymous.org gamcare.org.uk spelpaus.se trysilex.com").split()


def query(name):
    labels = b"".join(bytes([len(p)]) + p.encode() for p in name.split("."))
    return struct.pack(">HHHHHH", 0, 0x0100, 1, 0, 0, 0) + labels + b"\0" + struct.pack(">HH", 1, 1)


def verdict(msg):
    if len(msg) < 12:
        return "no answer"
    rcode, answers = msg[3] & 15, struct.unpack(">H", msg[6:8])[0]
    return "blocked" if rcode == 3 else "open" if rcode == 0 and answers else f"rcode {rcode}, {answers} answers"


def doh(ip, port, name, cafile):
    cmd = ["curl", "-s", "--http2", "-m", "8", "--resolve", f"{HOST}:{port}:{ip}", "-H",
           "content-type: application/dns-message", "--data-binary", "@-", f"https://{HOST}:{port}/dns-query"]
    return verdict(subprocess.run(cmd + (["--cacert", cafile] if cafile else []), input=query(name), capture_output=True).stdout)


def dot(ip, port, names, cafile):
    """One connection for every name, as Android does: it sends the server's name and no ALPN
    (DnsTlsSocket.cpp). Also returns days left on the certificate."""
    ctx = ssl.create_default_context(cafile=cafile)
    out = {}
    with ctx.wrap_socket(socket.create_connection((ip, port), 8), server_hostname=HOST) as s:
        days = (ssl.cert_time_to_seconds(s.getpeercert()["notAfter"]) - time.time()) / 86400
        f = s.makefile("rb")
        for n in names:
            q = query(n)
            s.sendall(struct.pack(">H", len(q)) + q)
            out[n] = verdict(f.read(struct.unpack(">H", f.read(2))[0]))
    return out, days


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ip", action="append")
    ap.add_argument("--host", default=HOST)
    ap.add_argument("--https-port", type=int, default=443)
    ap.add_argument("--tls-port", type=int, default=853)
    ap.add_argument("--cafile")
    a = ap.parse_args()
    globals()["HOST"] = a.host
    ips = a.ip or sorted({r[4][0] for r in socket.getaddrinfo(a.host, 443, socket.AF_INET, socket.SOCK_STREAM)})
    want = {**{d: "blocked" for d in BLOCKED}, **{d: "open" for d in OPEN}}
    bad = 0
    for ip in ips:
        t = time.time()
        problems = []
        with ThreadPoolExecutor(8) as ex:
            got = dict(zip(want, ex.map(lambda d: doh(ip, a.https_port, d, a.cafile), want)))
        problems += [f"iPhone {d}: {got[d]}, expected {w}" for d, w in want.items() if got[d] != w]
        try:
            got, days = dot(ip, a.tls_port, list(want), a.cafile)
            problems += [f"Android {d}: {got[d]}, expected {w}" for d, w in want.items() if got[d] != w]
            if days < 14:
                problems.append(f"certificate ends in {days:.0f} days")
        except OSError as e:
            problems.append(f"Android: {e}")
        print(f"{ip}: {'OK' if not problems else 'FAILED'} ({len(want)} sites, both ways, {time.time() - t:.1f} s)")
        print("".join(f"  {p}\n" for p in problems), end="")
        bad += bool(problems)
    sys.exit(1 if bad or not ips else 0)


if __name__ == "__main__":
    main()
