"""Summarise a HWMonitor CSV log of a probe run: idle before, the loaded period (utilisation >= 25 %), peaks, 30 s
window means from the start of load, late plateau, per-core power and utilisation, clock and fan."""
import csv, statistics as st, sys
def load(path):
    rows=list(csv.reader(open(path,encoding='latin-1')))
    hdr=rows[1]; data=[[float(x) if x else None for x in r] for r in rows[2:] if r and r[0].replace('.','',1).isdigit()]
    return hdr, data
def summary(path, label):
    hdr,data=load(path); c=lambda n:[r[hdr.index(n)] for r in data]
    t=c('Time [s]'); u=c('Processor Utilization [%]')
    L=[i for i,x in enumerate(u) if x and x>=25]; a,b=L[0],L[-1]
    out={'label':label,'interval':st.median(t[i+1]-t[i] for i in range(len(t)-1)),'load_s':t[b]-t[a],'rows':len(t)}
    for key,name in (('ccd0','CCD #0 Temperature [°C]'),('ccd1','CCD #1 Temperature [°C]'),('pkg','Package Temperature [°C]'),
                     ('cmax','Cores (Max) Temperature [°C]'),('power','Package Power [W]'),('clock','Cores (Max) Clock Speed [MHz]'),
                     ('fan','CPU Rotation Speed [RPM]'),('util','Processor Utilization [%]')):
        v=c(name); out[key]={'idle':round(st.mean(v[i] for i in range(0,a)),1) if a>0 else None,
                             'peak':round(max(v[i] for i in range(a,b+1)),2),
                             'windows':[round(st.mean(v[i] for i in range(a,b+1) if s<=t[i]-t[a]<s+30),1) for s in range(0,int(t[b]-t[a]),30) if any(s<=t[i]-t[a]<s+30 for i in range(a,b+1))],
                             'late60':round(st.mean(v[i] for i in range(a,b+1) if t[b]-t[i]<=60),1)}
    out['core_power']=[round(st.mean(data[i][hdr.index(f'Core #{n} Power [W]')] for i in range(a,b+1)),1) for n in range(12)]
    out['core_temp_late60']=[round(st.mean(data[i][hdr.index(f'Core #{n} Temperature [°C]')] for i in range(a,b+1) if t[b]-t[i]<=60),1) for n in range(12)]
    out['cpu_util']=[round(st.mean(data[i][hdr.index(f'CPU #{n} Utilization [%]')] for i in range(a,b+1))) for n in range(24)]
    return out
if __name__=='__main__':
    import json
    for path,label in zip(sys.argv[1::2],sys.argv[2::2]):
        s=summary(path,label)
        print(f"== {label}: interval {s['interval']} s, load {s['load_s']:.1f} s")
        for k in ('ccd0','ccd1','pkg','cmax','power','clock','fan'):
            print(f"  {k:6s} idle {s[k]['idle']}  peak {s[k]['peak']}  late60 {s[k]['late60']}  30s-windows {s[k]['windows']}")
        print('  core power W  ', s['core_power']); print('  core temp late', s['core_temp_late60']); print('  cpu util %   ', s['cpu_util'])
