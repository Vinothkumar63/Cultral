import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','Main_cult.settings')
import django
django.setup()
from django.urls import reverse, get_resolver
resolver = get_resolver()
names = sorted([name for name in resolver.reverse_dict.keys() if isinstance(name,str)])
print('Total named URLs:', len(names))
for n in names:
    print('-', n)
for test in ['student_login','logout','Sub_cult:student_login','Sub_cult:logout']:
    try:
        print('\nreverse(%r) ->' % test, reverse(test))
    except Exception as e:
        print('\nreverse(%r) -> ERROR: %r' % (test, e))
