import argparse, re, sys
def estimate(text, wpm=200):
    words=len(re.findall(r"\S+",text))
    minutes=words/wpm if wpm else 0
    return words,minutes
def format_minutes(minutes):
    total=int(round(minutes*60)); return f"{total//60}m {total%60:02d}s"
def main(argv=None):
    p=argparse.ArgumentParser(description="Estimate reading/speaking time")
    p.add_argument("input",nargs="?"); p.add_argument("--mode",choices=["read","speak"],default="read")
    p.add_argument("--wpm",type=int)
    a=p.parse_args(argv)
    text=open(a.input,encoding="utf-8").read() if a.input else sys.stdin.read()
    wpm=a.wpm or (150 if a.mode=="speak" else 200)
    words,minutes=estimate(text,wpm)
    print(f"{words} words at {wpm} wpm = {format_minutes(minutes)} ({a.mode})")
    return 0
if __name__=="__main__": raise SystemExit(main())
