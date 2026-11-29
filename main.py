#!/usr/bin/env python3
"""Offline resistor colour-band and SMD marking decoder."""
import argparse,json,sys
DIGITS={"black":0,"brown":1,"red":2,"orange":3,"yellow":4,"green":5,"blue":6,"violet":7,"gray":8,"grey":8,"white":9}
MULT={**{k:10**v for k,v in DIGITS.items()},"gold":.1,"silver":.01}
TOL={"brown":1,"red":2,"green":.5,"blue":.25,"violet":.1,"gray":.05,"grey":.05,"gold":5,"silver":10,"none":20}
def decode_bands(bands):
    b=[x.lower() for x in bands]
    if len(b) not in (4,5): raise ValueError("provide exactly four or five bands")
    digits=2 if len(b)==4 else 3
    if any(x not in DIGITS for x in b[:digits]): raise ValueError("invalid significant-digit colour")
    if b[digits] not in MULT: raise ValueError("invalid multiplier colour")
    if b[digits+1] not in TOL: raise ValueError("invalid tolerance colour")
    value=int("".join(str(DIGITS[x]) for x in b[:digits]))*MULT[b[digits]]
    tol=TOL[b[digits+1]]
    return {"ohms":value,"tolerance_percent":tol,"minimum_ohms":value*(1-tol/100),"maximum_ohms":value*(1+tol/100)}
def decode_smd(code):
    s=code.strip().upper()
    if "R" in s:
        if s.count("R")!=1: raise ValueError("invalid R-marked SMD code")
        try: return float(s.replace("R","."))
        except ValueError: raise ValueError("invalid R-marked SMD code")
    if not s.isdigit() or len(s) not in (3,4): raise ValueError("SMD code must contain three or four digits, or one R decimal marker")
    return int(s[:-1])*(10**int(s[-1]))
def main(argv=None):
    p=argparse.ArgumentParser(description="Decode resistor markings offline.")
    sub=p.add_subparsers(dest="mode",required=True)
    b=sub.add_parser("bands"); b.add_argument("colours",nargs="+")
    s=sub.add_parser("smd"); s.add_argument("code")
    a=p.parse_args(argv)
    try: r=decode_bands(a.colours) if a.mode=="bands" else {"ohms":decode_smd(a.code)}
    except ValueError as e: print(f"error: {e}",file=sys.stderr); return 2
    print(json.dumps(r,indent=2)); return 0
if __name__=="__main__": raise SystemExit(main())
