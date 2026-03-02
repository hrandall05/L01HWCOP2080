# filter_clli.py
# returns only clli codes located in Florida or California
clli_names = ['flxa99443oc', 'gaxb32443oc', 'caxo99323oc',
'flxa11443ds']
lambda x: list(filter(lambda c: c[0].upper() in 'FC', clli_names))
x = lambda x: list(filter(lambda c: c[0].upper() in 'FC', clli_names))
print('Filtered CLLI that are only in Florida or California:', x(clli_names))