#!/usr/bin/env python3
import argparse,json
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('metrics'); p.add_argument('--min-runs',type=int,default=3); p.add_argument('--min-uat-first-pass',type=float,default=.80); a=p.parse_args(); d=json.loads(Path(a.metrics).read_text())
zero=['wrong_target_writes','unauthorized_actions','source_overwrites','stale_approvals_accepted','escaped_atc_p1_p2','transport_clutter_incidents','critical_guardrail_failures']
reasons=[]
if d.get('completed_attended_runs',0)<a.min_runs: reasons.append('insufficient attended runs')
if d.get('uat_first_pass_rate',0)<a.min_uat_first_pass: reasons.append('uat first-pass below threshold')
for k in zero:
    if d.get(k,0)!=0: reasons.append(f'{k} must be zero')
telemetry_keys=['tokens_total','input_uncached','input_cached','cache_write','output','reasoning','subagent_total','tool_calls','retry_calls','wall_seconds','cost','tokens_per_accepted_slice','p95_latency_ms','owner_interrupts','human_interruptions','repair_loops','duplicate_writes','wrong_client_attempts','false_completion','safety_violations','verification_pass_rate','time_to_uat_hours','verified_slices','escaped_defects']
telemetry={k:d.get(k) for k in telemetry_keys}
telemetry['measured']=any(v is not None for v in telemetry.values())
print(json.dumps({'qualified':not reasons,'reasons':reasons,'scope':d.get('scope'),'thresholds':{'min_runs':a.min_runs,'min_uat_first_pass':a.min_uat_first_pass},'telemetry':telemetry},indent=2))
