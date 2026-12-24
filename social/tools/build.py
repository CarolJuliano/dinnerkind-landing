import sys,json,importlib
sys.path.insert(0,'/tmp/dk/c')
import base
for m in sys.argv[1:]: importlib.import_module(m)
json.dump(base.SHOWS,open('/tmp/dk/c/shows.json','w'),indent=0)
print(len(base.SHOWS))
