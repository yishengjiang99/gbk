# make <dir>_<key> with only that part. usage: python3 stem.py <dir> <key>
import sys,json,os,shutil
D,k=sys.argv[1],sys.argv[2];O=f"{D}_{k}";os.makedirs(O,exist_ok=True)
P=json.load(open(D+"/plan.json"));json.dump({kk:(v if kk==k else []) for kk,v in P.items()},open(O+"/plan.json","w"))
shutil.copy(D+"/song.json",O+"/song.json")
