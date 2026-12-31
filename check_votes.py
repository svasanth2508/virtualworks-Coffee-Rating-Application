"""Concurrent vote and persistence checker for the Daily Grind Flask API."""
import argparse
import concurrent.futures
import json
import pathlib
import urllib.error
import urllib.request

parser=argparse.ArgumentParser()
parser.add_argument("--base",default="http://127.0.0.1:5000")
parser.add_argument("--votes",type=int,default=100)
parser.add_argument("--after-restart",action="store_true")
args=parser.parse_args()
base=args.base.rstrip("/")
marker=pathlib.Path(__file__).with_name(".votes_check_marker")

def request(method,path):
    req=urllib.request.Request(base+path,method=method,headers={"Accept":"application/json"})
    try:
        with urllib.request.urlopen(req,timeout=20) as response:
            return response.status,json.loads(response.read().decode())
    except urllib.error.HTTPError as error:
        return error.code,json.loads(error.read().decode())

def items():
    status,data=request("GET","/items")
    assert status==200 and isinstance(data,list),"GET /items failed"
    return data

def main():
    current=items()
    assert 4<=len(current)<=6,"Expected between 4 and 6 coffees"
    counts={str(item["id"]):item["votes"] for item in current}
    if args.after_restart:
        assert marker.exists(),"Run the checker once before restarting the server"
        assert counts==json.loads(marker.read_text()),"Vote counts changed after restart"
        print("PASS: vote counts persisted after restart")
        return
    item=current[0]
    start=item["votes"]
    status,_=request("POST",f"/items/{item['id']}/vote")
    assert status==200,"Single vote failed"
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
        statuses=list(pool.map(lambda _:request("POST",f"/items/{item['id']}/vote")[0],range(args.votes)))
    assert all(status==200 for status in statuses),"One or more concurrent votes failed"
    after=items()
    saved=next(row["votes"] for row in after if row["id"]==item["id"])
    assert saved==start+1+args.votes,f"Expected {start+1+args.votes}, got {saved}"
    assert request("POST","/items/999999/vote")[0]==404,"Unknown ID should return 404"
    marker.write_text(json.dumps({str(row["id"]):row["votes"] for row in after}))
    print(f"PASS: {args.votes} concurrent votes counted exactly; unknown ID returns 404")
    print("Restart Flask, then run: python check_votes.py --after-restart")

if __name__=="__main__":
    main()
