import csv, collections, pathlib, shutil
def read(name):
    with open(name,newline='') as f: return list(csv.DictReader(f))
def write(name, rows):
    with open(name,'w',newline='') as f: csv.writer(f).writerows(rows)
shutil.copyfile('practice-data.csv','working-copy.csv')
rows=read('working-copy.csv')
allowed={'LAB-01','LAB-02','LAB-03'}
def inventory(data):
    if not data: return 'Rejected empty input'
    counts=collections.Counter()
    for row in data:
        key=row['asset']
        if key not in allowed: return 'Rejected '+key+' at '+row['event_id']
        counts[key]+=1
    return counts
counts=inventory(rows)
write('Asset_Register.csv',[['Asset ID','Owner','Event count','Ownership status']]+[[key,'',counts[key],'Owner not supplied'] for key in sorted(counts)])
tests=read('validation-template.csv')
bad=[dict(r) for r in rows]
bad[0]['asset']='LAB-99'
expected=['3 assets / 24 events / counts 8, 10, 6','Rejected empty input','Rejected LAB-99 at EVENT-0001']
actual=[f'{len(counts)} assets / {sum(counts.values())} events / counts '+', '.join(str(counts[k]) for k in sorted(counts)),inventory([]),inventory(bad)]
log=[]
for i,t in enumerate(tests):
    result='PASS' if actual[i]==expected[i] else 'FAIL'
    t.update(expected=expected[i],observed=actual[i],pass_fail=result,evidence='Evidence.txt - '+t['test_id'])
    log.extend([t['test_id']+' | '+t['test_case']+' | '+result, 'Expected  '+expected[i], 'Observed  '+actual[i]])
    if i==0:
        for key in sorted(counts):
            log.append(key+'   '+', '.join(r['event_id'] for r in rows if r['asset']==key))
    else: log.append(['','Input   zero rows','Synthetic copy   EVENT-0001 changed from LAB-02 to LAB-99'][i])
    log.append('')
write('Validation_Results.csv',[list(tests[0])]+[list(t.values()) for t in tests])
pathlib.Path('Evidence.txt').write_text('\n'.join(log))
print(actual)
