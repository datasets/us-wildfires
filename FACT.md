# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/us-wildfires.csv')))
m=lambda a,b,k: sum(int(x[k]) for x in r if a<=int(x['year'])<=b)/(b-a+1)
print('1985-94', m(1985,1994,'fires'), m(1985,1994,'acres'), '2016-25', m(2016,2025,'fires'), m(2016,2025,'acres'))
print(sorted((int(x['acres']),x['year']) for x in r if int(x['acres'])>9e6))
print([x for x in r if x['year'] in ('1983','1984','1985','2025')])
PY
```

Expected: 1985-1994 average 72,904 fires and 3,041,549 acres; 2016-2025 average 63,405 fires and 7,054,337 acres (2.3 times the area). Years above 9 million acres: 2006, 2007, 2012, 2015 (10,125,149, the record), 2017, 2020. 1983 18,229 fires, 1984 20,493, 1985 82,591. 2025: 77,850 fires, 5,131,474 acres.
