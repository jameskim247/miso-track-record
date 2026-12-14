"""Forward Core milestones. Preliminary cash is excluded from settled results."""
import csv
from records import CORE,FIRST,D,six,require,table,signed
from settlement import amount,digest

PATH=CORE/'market.csv'
FIELDS='date stage submitted_mwh da_crossed_mwh awarded_mwh gross_pnl fees pnl commitment_sha256 evidence_sha256 proof_id'.split()
NAMES={'sealed':'Sealed','day_ahead':'Day-ahead prices','preliminary':'Preliminary RT','settled':'Final RT',
       'missing_decision':'Missing decision','unverified_decision':'Unverified decision'}

def render(evidence, marks=None):
    expected=[e for e in evidence if e['date']>=FIRST]
    if marks is None:
        with PATH.open(encoding='utf-8',newline='') as h:
            rows=list(csv.DictReader(h))
        require([r['date'] for r in rows]==[e['date'] for e in expected],'Market calendar')
        marks={r['date']:r for r in rows}
    result=[]
    for e in expected:
        day=e['date']
        stage=e['status']
        r=dict(date=day,submitted_mwh=e.get('placed_mw',''),commitment_sha256=e.get('commitment_sha256',''))
        if stage=='pending_settlement':
            m=marks.get(day,dict(stage='sealed'))
            stage=m['stage']
            require(stage in ('sealed','day_ahead','preliminary'),'Unexpected pending stage')
            if stage!='sealed':
                require(r['commitment_sha256']==m['commitment_sha256'] and digest(m['evidence_sha256']),'Interim evidence')
                crossed=amount(m['da_crossed_mwh'])
                require(0<=crossed<=amount(e['placed_mw']),'Crossed quantity')
                r.update(da_crossed_mwh=six(crossed),evidence_sha256=m['evidence_sha256'])
                if stage=='preliminary':
                    award=amount(m['awarded_mwh'])
                    gross,fees,pnl=(amount(m[k]) for k in ('gross_pnl','fees','pnl'))
                    require(0<=award<=crossed and fees==award*D('0.13') and gross-fees==pnl,'Interim cash')
                    r.update(awarded_mwh=six(award),gross_pnl=six(gross),fees=six(fees),pnl=six(pnl))
        elif stage=='settled':
            r.update(awarded_mwh=e['awarded_mw'],pnl=e['pnl'],gross_pnl=e['gross_pnl'],
                     fees=e['fees'],evidence_sha256=e['evidence_sha256'])
        else:
            require(stage in ('missing_decision','unverified_decision'),'Market status')
        result.append(signed(FIELDS,dict(r,stage=stage)))
    return table(result,FIELDS),result

def overview(rows):
    def qty(x):return format(D(x),',.1f') if x else '—'
    def cash(x):
        if not x:return '—'
        a=D(x)
        return ('−' if a<0 else '')+f'${abs(a):,.2f}'
    lines=['## Forward paper trading','',
           '| Operating day | Stage | Submitted MWh | DA crossings¹ MWh | Modeled awards MWh | Net P&L |',
           '|---|---|---:|---:|---:|---:|']
    for r in rows[-7:][::-1]:
        lines.append('| '+' | '.join([r['date'],NAMES[r['stage']],qty(r['submitted_mwh']),qty(r['da_crossed_mwh']),qty(r['awarded_mwh']),cash(r['pnl'])])+' |')
    lines.extend(['','¹ Day-ahead crossings show quantity passing the auction price test before the disconnected-node check. Final rows show modeled awards in place of crossings.','',
        'Core seals decisions before [MISO’s day-ahead close](https://help.misoenergy.org/knowledgebase/article/KA-01129/en-us). After delivery, preliminary net P&L requires both preliminary real-time prices and the operating-day dead-node report. Only final real-time results enter performance totals. Figures are simulated and may be revised. A dash means unavailable or inapplicable.','',
        '[All forward dates](data/core/market.csv) · [Settled performance and pending decisions](data/core/daily.csv) · [MISO market reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/)'])
    return '\n'.join(lines)
