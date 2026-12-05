import sys,re
from pathlib import Path
def audit(names):
 d={};err=[]
 for n in names:
  m=re.match(r"^(\d+)[_-].+\.sql$",n,re.I)
  if not m:err.append("unrecognized: "+n);continue
  v=int(m.group(1))
  if v in d:err.append(f"duplicate {v}: {d[v]} and {n}")
  d[v]=n
 nums=sorted(d)
 for a,b in zip(nums,nums[1:]):
  if b>a+1:err.append(f"gap {a}..{b}")
 return nums,err
if __name__=="__main__":
 p=Path(sys.argv[1])
 if not p.is_dir():print("Expected a directory");raise SystemExit(2)
 n,e=audit([x.name for x in p.iterdir() if x.is_file()]);print("Versions:",n);print("\n".join(e) if e else "No version gaps.")
 raise SystemExit(bool(e))