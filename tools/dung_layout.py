import json, sys
p = json.load(open('Đóm.json', encoding='utf8'))
for n in sys.argv[1:]:
    e = [x for x in p['externalLayouts'] if x['name'] == n][0]
    print('==', n, e['associatedLayout'])
    for i in e['instances']:
        iv = {v['name']: v['value'] for v in i['initialVariables']}
        print('  ', i['name'], int((i['x'] - 40) / 96), int((i['y'] - 60) / 96), iv)
