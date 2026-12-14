#!/usr/bin/env python3
"""
Momentum Radar — Kraken Daily Research Scanner v0.2
Research-only. Reads *_1440.csv files directly from a Kraken OHLCVT ZIP.
Standard library only. Does not extract or modify the source archive.
Expected row schema: timestamp, open, high, low, close, volume, trade_count
Calendar returns require exact UTC daily timestamps; bar returns are separate.
Missing candles are never filled. Candidate flags are exploratory, not signals.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, math, sys, zipfile
from datetime import datetime, timezone
from pathlib import Path

VERSION = "0.2.0"
DAY = 86400
FIELDS = [
    "source_member","symbol_from_filename","market_type","timestamp_utc",
    "open","high","low","close","volume","trade_count","gap_days_from_previous",
    "return_1d_calendar_pct","return_3d_calendar_pct","return_7d_calendar_pct","return_20d_calendar_pct",
    "return_1bar_pct","return_3bar_pct","return_7bar_pct","rvol20_prior","ema12","ema26","macd_line",
    "rsi14_simple","atr14","atr_pct","close_location","body_pct","prior20_observation_high",
    "flag_up_early_1d_ge_1pct","flag_down_move_1d_le_minus1pct","flag_rvol20_ge_1_5",
    "flag_prior20_high_break","flag_atr_pct_ge_5"
]

def sha256_file(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def parse_row(raw):
    if len(raw)<7: raise ValueError("fewer_than_7_fields")
    ts=int(float(raw[0])); o,h,l,c,v=map(float,raw[1:6]); trades=int(float(raw[6]))
    if ts<0 or not all(math.isfinite(x) for x in (o,h,l,c,v)): raise ValueError("non_finite_or_invalid_timestamp")
    if min(o,h,l,c)<=0 or v<0 or trades<0: raise ValueError("negative_or_zero_price_or_negative_volume")
    if h<max(o,c,l) or l>min(o,c,h): raise ValueError("ohlc_relationship_violation")
    return ts,o,h,l,c,v,trades

def ema_series(values,period):
    alpha=2.0/(period+1.0); out=[]; e=None
    for x in values:
        e=x if e is None else alpha*x+(1-alpha)*e
        out.append(e)
    return out

def rsi_simple(values,period=14):
    out=[None]*len(values)
    for i in range(period,len(values)):
        changes=[values[j]-values[j-1] for j in range(i-period+1,i+1)]
        gains=sum(max(x,0.0) for x in changes)/period
        losses=sum(max(-x,0.0) for x in changes)/period
        out[i]=100.0 if losses==0 and gains>0 else (50.0 if losses==0 and gains==0 else 100.0-100.0/(1.0+gains/losses))
    return out

def fmt_utc(ts):
    return datetime.fromtimestamp(ts,tz=timezone.utc).isoformat().replace("+00:00","Z")

def safe_pct(a,b):
    return (a/b-1.0)*100.0 if b not in (None,0) else None

def main():
    ap=argparse.ArgumentParser(description="Kraken daily OHLCVT research scanner v0.2")
    ap.add_argument("--zip",required=True,dest="zip_path"); ap.add_argument("--out",required=True,dest="out_dir")
    ap.add_argument("--early-up-pct",type=float,default=1.0)
    ap.add_argument("--down-move-pct",type=float,default=-1.0)
    ap.add_argument("--rvol-threshold",type=float,default=1.5)
    ap.add_argument("--atr-pct-threshold",type=float,default=5.0)
    args=ap.parse_args(); zip_path=Path(args.zip_path); out_dir=Path(args.out_dir); out_dir.mkdir(parents=True,exist_ok=True)
    features_path=out_dir/"daily_features.csv"; candidates_path=out_dir/"candidate_events.csv"; manifest_path=out_dir/"scan_manifest.json"
    manifest={
      "scanner":"Momentum Radar Kraken Daily Research Scanner","version":VERSION,"research_only":True,
      "source_zip":str(zip_path),"source_zip_sha256":sha256_file(zip_path),"source_modified":False,
      "market_type":"archive_market_type_unconfirmed","interval":"1440m","timestamp_interpretation":"Unix seconds; UTC",
      "member_count":0,"daily_files_found":0,"files_processed":0,"files_failed":0,"rows_read":0,"rows_valid":0,
      "malformed_rows":0,"invalid_rows":0,"duplicate_timestamps":0,"non_monotonic_rows":0,
      "gaps_over_one_day":0,"estimated_missing_daily_slots":0,"candidate_rows":0,
      "thresholds_are_exploratory_filters_not_signals":True,
      "thresholds":{"up_1d_calendar_pct":args.early_up_pct,"down_1d_calendar_pct":args.down_move_pct,
                    "rvol20_prior":args.rvol_threshold,"atr_pct":args.atr_pct_threshold},
      "indicator_notes":{
        "rvol20_prior":"current volume / mean of preceding 20 observations; current bar excluded",
        "rsi14_simple":"simple rolling average gains/losses, not Wilder RSI",
        "ema12_ema26":"recursive EMA seeded with first close; early values provisional",
        "atr14":"simple rolling mean of true range over 14 observations",
        "calendar_returns":"exact timestamp match at t-N*86400 only; missing target yields blank",
        "bar_returns":"observation-count returns, not calendar-day returns when gaps exist",
        "prior20_observation_high":"maximum high of preceding 20 observations; current bar excluded"},
      "limitations":["Filename-derived symbol is not canonical asset/contract identity.",
        "Market subtype is not inferred from filename.","No missing candles are filled.",
        "No full-market coverage claim is made.","Candidate flags are not validated signals or trading instructions."]}
    with zipfile.ZipFile(zip_path,"r") as zf, features_path.open("w",newline="",encoding="utf-8") as ff, candidates_path.open("w",newline="",encoding="utf-8") as cf:
        members=[n for n in zf.namelist() if n.lower().endswith("_1440.csv") and not n.endswith("/")]
        manifest["member_count"]=len(zf.namelist()); manifest["daily_files_found"]=len(members)
        fw=csv.DictWriter(ff,fieldnames=FIELDS); fw.writeheader()
        cw=csv.DictWriter(cf,fieldnames=FIELDS+["candidate_reasons"]); cw.writeheader()
        for member in sorted(members):
            manifest["files_processed"]+=1; symbol=Path(member).name[:-len("_1440.csv")]
            try:
                with zf.open(member,"r") as rawf:
                    reader=csv.reader(line.decode("utf-8-sig",errors="replace") for line in rawf)
                    rows=[]; seen=set(); prev_ts=None
                    for raw in reader:
                        if not raw or all(not x.strip() for x in raw): continue
                        manifest["rows_read"]+=1
                        try: rec=parse_row(raw)
                        except ValueError as e:
                            if str(e)=="fewer_than_7_fields": manifest["malformed_rows"]+=1
                            else: manifest["invalid_rows"]+=1
                            continue
                        ts=rec[0]
                        if ts in seen: manifest["duplicate_timestamps"]+=1; continue
                        if prev_ts is not None and ts<=prev_ts: manifest["non_monotonic_rows"]+=1; continue
                        seen.add(ts); prev_ts=ts; rows.append(rec); manifest["rows_valid"]+=1
                if not rows: continue
                ts_list=[r[0] for r in rows]; opens=[r[1] for r in rows]; highs=[r[2] for r in rows]
                lows=[r[3] for r in rows]; closes=[r[4] for r in rows]; volumes=[r[5] for r in rows]
                ema12=ema_series(closes,12); ema26=ema_series(closes,26); rsi=rsi_simple(closes,14)
                trs=[]
                for i in range(len(rows)):
                    pc=closes[i-1] if i else closes[i]
                    trs.append(max(highs[i]-lows[i],abs(highs[i]-pc),abs(lows[i]-pc)))
                atr=[None]*len(rows)
                for i in range(13,len(rows)): atr[i]=sum(trs[i-13:i+1])/14.0
                idx={ts:i for i,ts in enumerate(ts_list)}
                for i,r in enumerate(rows):
                    ts,o,h,l,c,v,ntrades=r; gap=None if i==0 else (ts-ts_list[i-1])/DAY
                    if gap is not None and gap>1:
                        manifest["gaps_over_one_day"]+=1
                        manifest["estimated_missing_daily_slots"]+=max(0,int(round(gap))-1)
                    def calret(days):
                        j=idx.get(ts-days*DAY); return safe_pct(c,closes[j]) if j is not None else None
                    def barret(bars): return safe_pct(c,closes[i-bars]) if i>=bars else None
                    pv=volumes[max(0,i-20):i]
                    rvol=v/(sum(pv)/len(pv)) if len(pv)==20 and sum(pv)>0 else None
                    ph=highs[max(0,i-20):i]; prior_high=max(ph) if len(ph)==20 else None
                    atr_pct=atr[i]/c*100.0 if atr[i] is not None and c else None
                    r1,r3,r7,r20=calret(1),calret(3),calret(7),calret(20)
                    flags={
                      "flag_up_early_1d_ge_1pct":r1 is not None and r1>=args.early_up_pct,
                      "flag_down_move_1d_le_minus1pct":r1 is not None and r1<=args.down_move_pct,
                      "flag_rvol20_ge_1_5":rvol is not None and rvol>=args.rvol_threshold,
                      "flag_prior20_high_break":prior_high is not None and c>prior_high,
                      "flag_atr_pct_ge_5":atr_pct is not None and atr_pct>=args.atr_pct_threshold}
                    reasons=[k for k,val in flags.items() if val]
                    out={"source_member":member,"symbol_from_filename":symbol,"market_type":"archive_market_type_unconfirmed",
                      "timestamp_utc":fmt_utc(ts),"open":o,"high":h,"low":l,"close":c,"volume":v,"trade_count":ntrades,
                      "gap_days_from_previous":gap,"return_1d_calendar_pct":r1,"return_3d_calendar_pct":r3,
                      "return_7d_calendar_pct":r7,"return_20d_calendar_pct":r20,"return_1bar_pct":barret(1),
                      "return_3bar_pct":barret(3),"return_7bar_pct":barret(7),"rvol20_prior":rvol,
                      "ema12":ema12[i],"ema26":ema26[i],"macd_line":ema12[i]-ema26[i],
                      "rsi14_simple":rsi[i],"atr14":atr[i],"atr_pct":atr_pct,
                      "close_location":((c-l)/(h-l)) if h>l else 0.5,"body_pct":((c-o)/o*100.0) if o else None,
                      "prior20_observation_high":prior_high,**{k:int(vv) for k,vv in flags.items()}}
                    fw.writerow(out)
                    if reasons: out["candidate_reasons"]=";".join(reasons); cw.writerow(out); manifest["candidate_rows"]+=1
            except Exception as exc:
                manifest["files_failed"]+=1; print(f"FILE_ERROR {member}: {type(exc).__name__}: {exc}",file=sys.stderr)
    manifest["completed_utc"]=datetime.now(timezone.utc).isoformat().replace("+00:00","Z")
    manifest["outputs"]={"daily_features_csv":str(features_path),"candidate_events_csv":str(candidates_path),"manifest_json":str(manifest_path)}
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({k:manifest[k] for k in ["version","daily_files_found","files_processed","files_failed","rows_valid",
      "malformed_rows","invalid_rows","duplicate_timestamps","non_monotonic_rows","gaps_over_one_day",
      "estimated_missing_daily_slots","candidate_rows"]}|{"output_dir":str(out_dir)},ensure_ascii=False,indent=2))

if __name__=="__main__": main()
