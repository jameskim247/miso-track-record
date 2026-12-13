"""Check the aggregate receipts and signed forward decision timestamps."""
import datetime as dt
import json
import os
import re
import shutil
import subprocess
from zoneinfo import ZoneInfo
from records import BEGIN, END, FIRST, DAY, PROOF, D, date, sha, canonical, require, six

AMOUNTS = {'awarded_mw', 'gross_pnl', 'fees', 'pnl'}
BASE = {'date', 'source', 'placed_mw', 'evidence_sha256', 'unpriced_orders', 'missing_auction_prices'}
UNPRICED = {'2023-06-01':11, '2023-06-02':11}


def digest(value):
    return bool(re.fullmatch('[0-9a-f]{64}', value))


def amount(value):
    n = D(value)
    require(n.is_finite() and value==six(n), 'Invalid amount precision')
    return n


def timestamp(c, path):
    def openssl(*args):
        binary = shutil.which('openssl')
        if not binary and os.name=='nt':
            binary = os.path.join(os.environ['ProgramFiles'],'Git','usr','bin','openssl.exe')
        require(binary, 'OpenSSL is required for signed timestamps')
        out = subprocess.run([binary,'ts',*args],capture_output=True,text=True,timeout=15,
                             env={**os.environ, 'LC_ALL':'C'})
        require(out.returncode==0, 'Invalid timestamp response for '+c['date'])
        return out.stdout
    certs = '/etc/ssl/certs/ca-certificates.crt'
    if not os.path.isfile(certs):
        import certifi
        certs = certifi.where()
    detail = openssl('-reply','-in',str(path),'-text')
    require('Hash Algorithm: sha256' in detail, 'Timestamp algorithm')
    text = re.search(r'Time stamp: (.*)',detail)[1]
    when = dt.datetime.strptime(' '.join(text.split()),'%b %d %H:%M:%S %Y GMT').replace(tzinfo=dt.timezone.utc)
    response = openssl('-verify','-digest',c['commitment_sha256'],'-in',str(path),
                       '-CAfile',certs,'-attime',str(int(when.timestamp())))
    require('Verification: OK' in response and when.isoformat()==c['sealed_utc'], 'Timestamp mismatch')
    local = when.astimezone(ZoneInfo('America/New_York'))
    require(local.date()==date(c['date'])-DAY and local.hour==10 and local.minute<30, 'Outside bid window')


def read(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    require(raw==canonical(data)+b'\n' and data['date']==path.stem, 'Receipt encoding or date '+path.name)
    return data,sha(raw)


def priced(r):
    require(type(r['missing_auction_prices']) is int and r['missing_auction_prices']>=0, 'Missing price count')
    placed = amount(r['placed_mw'])
    require(0<=placed<=288000, 'Daily submitted volume')
    if not r['unpriced_orders']:
        awards, fees = amount(r['awarded_mw']), amount(r['fees'])
        require(0<=awards<=placed and fees==D('0.13')*awards, 'Volume or fees '+r['date'])
        require(amount(r['gross_pnl'])-fees==amount(r['pnl']), 'Cash mismatch '+r['date'])


def calendar(first,last):
    for i in range((date(last)-date(first)).days+1):
        yield (date(first)+i*DAY).isoformat()


def validated():
    folder = PROOF/'settlements'
    commits = PROOF/'commitments'
    used = set()
    evidence = []
    for day in calendar(BEGIN,END):
        path = folder/(day+'.json')
        r, h = read(path)
        used.add(path)
        count = UNPRICED.get(day,0)
        require(set(r)==(BASE if count else BASE | AMOUNTS) and
                type(r['unpriced_orders']) is int and r['unpriced_orders']==count and
                r['source']=='replay' and digest(r['evidence_sha256']), 'Replay receipt '+day)
        priced(r)
        evidence.append(dict(r, status='pending_settlement' if count else 'settled', receipt_sha256=h))
    paths = sorted(commits.glob('*.json'))
    if paths:
        require([p.stem for p in paths]==list(calendar(FIRST,paths[-1].stem)), 'Forward calendar gap')
    for p in paths:
        used.add(p)
        c,_ = read(p)
        day = p.stem
        label = c['status']
        if label in ('missing_decision','unverified_decision'):
            require(set(c)=={'date','status'}, 'Unverified data')
            evidence.append(dict(c,source='forward'))
            continue
        require(set(c)=={'date','status','placed_mw','sealed_utc','commitment_sha256'} and
                label=='sealed' and digest(c['commitment_sha256']) and
                0<=amount(c['placed_mw'])<=288000, 'Decision commitment '+day)
        token = p.with_suffix('.tsr')
        used.add(token)
        timestamp(c,token)
        path = folder/p.name
        if not path.is_file():
            evidence.append(dict(c,source='forward',status='pending_settlement'))
            continue
        used.add(path)
        r,h = read(path)
        require(set(r)==BASE | AMOUNTS | {'commitment_sha256','missing_auction_prices'}
                and r['source']=='forward' and digest(r['evidence_sha256']) and
                r['commitment_sha256']==c['commitment_sha256'] and r['placed_mw']==c['placed_mw']
                and type(r['unpriced_orders']) is int and r['unpriced_orders']==0 and
                type(r['missing_auction_prices']) is int and r['missing_auction_prices']>=0, 'Settlement link '+day)
        priced(r)
        evidence.append(dict(r, status='settled', receipt_sha256=h))
    require(used=={p for p in PROOF.rglob('*') if p.is_file()}, 'Extra or missing proof file')
    return evidence, used
