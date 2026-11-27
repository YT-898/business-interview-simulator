"""Build the deterministic practice database used in the data round (SQLite).
Usage: python seed_practice_db.py [path/to/practice.db]
"""
import sqlite3, math, datetime as dt, sys
def lcg(seed):
    s = seed
    while True:
        s = (1103515245 * s + 12345) % 2**31
        yield s / 2**31
r = lcg(42)
def z():
    return sum(next(r) for _ in range(12)) - 6
assets = [("ACWI","Equity",100,0.012),("EWH","Equity",20,0.015),("TLT","Bond",90,0.008),
          ("LQD","Bond",105,0.005),("GLD","Commodity",180,0.010),("DBC","Commodity",22,0.013)]
days=[]; d=dt.date(2026,9,1)
while len(days)<30:
    if d.weekday()<5: days.append(d)
    d+=dt.timedelta(days=1)
con=sqlite3.connect(sys.argv[1] if len(sys.argv)>1 else "practice.db")
cur=con.cursor()
cur.executescript("""
DROP TABLE IF EXISTS prices; DROP TABLE IF EXISTS trades; DROP TABLE IF EXISTS clients; DROP TABLE IF EXISTS holdings;
CREATE TABLE prices(ticker TEXT, asset_class TEXT, trade_date TEXT, close REAL);
CREATE TABLE trades(trade_id INTEGER, trader TEXT, ticker TEXT, side TEXT, qty INTEGER, price REAL, trade_ts TEXT);
CREATE TABLE clients(client_id INTEGER, name TEXT, risk_profile TEXT, aum_usd REAL);
CREATE TABLE holdings(client_id INTEGER, ticker TEXT, weight REAL);
""")
for t,ac,p0,vol in assets:
    p=p0
    for i,day in enumerate(days):
        if i: p=round(p*math.exp(vol*z()),2)
        cur.execute("INSERT INTO prices VALUES (?,?,?,?)",(t,ac,day.isoformat(),p))
traders=["Amy","Ben","Chloe"]; tid=1
for i in range(40):
    t=assets[int(next(r)*6)][0]; tr=traders[int(next(r)*3)]
    side="BUY" if next(r)<0.55 else "SELL"; qty=int(next(r)*10+1)*100
    day=days[int(next(r)*30)]
    px=cur.execute("SELECT close FROM prices WHERE ticker=? AND trade_date=?",(t,day.isoformat())).fetchone()[0]
    ts=f"{day.isoformat()} {9+int(next(r)*7):02d}:{int(next(r)*60):02d}:00"
    cur.execute("INSERT INTO trades VALUES (?,?,?,?,?,?,?)",(tid,tr,t,side,qty,px,ts)); tid+=1
    if i in (7,23):
        cur.execute("INSERT INTO trades VALUES (?,?,?,?,?,?,?)",(tid,tr,t,side,qty,px,ts)); tid+=1
clients=[(1,"Mr Chan","Moderate",5_000_000),(2,"Ms Lee","Conservative",3_000_000),
         (3,"Dr Wong","Aggressive",8_000_000),(4,"Mrs Ho","Conservative",2_000_000)]
cur.executemany("INSERT INTO clients VALUES (?,?,?,?)",clients)
hold={1:[("ACWI",.40),("EWH",.10),("TLT",.25),("LQD",.15),("GLD",.10)],
      2:[("ACWI",.30),("EWH",.15),("TLT",.30),("LQD",.25)],
      3:[("ACWI",.50),("EWH",.30),("GLD",.10),("DBC",.10)],
      4:[("ACWI",.20),("TLT",.40),("LQD",.30),("GLD",.10)]}
for c,hs in hold.items():
    for t,w in hs: cur.execute("INSERT INTO holdings VALUES (?,?,?)",(c,t,w))
con.commit()
