"""Run the first wave with bounded event notifications to the current leader."""
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import omo_round as driver
import omo_wake as wake

def confirmed_hold(state):
    # UNKNOWN_SEND is also a write-ahead checkpoint while a request is in flight.
    return (state.get("state") in driver.HOLD and
            not (state["state"] == "UNKNOWN_SEND" and
                 state.get("note") in ("create pending", "delivery pending")))


def main(thread):
    jobs=json.loads(driver.read(driver.ROOT/'jobs/round_37.json'))
    render=driver.render
    def emit(folder, tracks):
        render(folder,tracks)
        records={j['track']:json.loads(driver.read(folder/(j['track']+'.json')) or '{}') for j in tracks}
        states={key:val.get('state') for key,val in records.items()}
        if any(confirmed_hold(v) for v in records.values()):
            signal('blocked')
        elif states.get('C1')=='DONE' and any(states[t]=='DONE' for t in ('A1','A2','A3')) and sum(v in driver.END for v in states.values())<10:
            signal('core')
    def signal(event):
        if (wake.OUT/('wake_37_'+event)).exists():
            return
        try:
            wake.post(37,event,thread)
        except Exception as exc:
            print('callback error',type(exc).__name__,flush=True)
    driver.render=emit
    with driver.lock():
        try:
            complete=driver.run_round(37,jobs,0,4)
        except Exception:
            signal('blocked')
            raise
    signal('explore' if complete else 'blocked')

if __name__=='__main__':
    main(sys.argv[1])
