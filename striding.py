Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> '''STRIDING'''
'STRIDING'
>>> a="Machine Learning"
>>> a[1:7:2]
'ahn'
>>> '''Machine Learning
...    0123456789......
...    a[1:7 =achine
...           123456
...     a[1:7:2] =ahn'''
'Machine Learning\n   0123456789......\n   a[1:7 =achine\n          123456\n    a[1:7:2] =ahn'
>>> a[2:14:3]
'cnLr'
>>> a[3:15:2]
'hn eri'
>>> a[1:11:4]
'ane'
>>> ''' Negative striding'''
' Negative striding'
>>> a="python course
SyntaxError: unterminated string literal (detected at line 1)
>>> a="python course"
>>> a[-1:-9:-3]
'eu '
>>> a[-2:-12:-4]
'sch'
>>> a[-3:-13:-2]
'ro ot'
>>> a[-4:-10:-3]
'u '
>>> '''in positive striding highest to lowest is not possible and in negative striding lowest to highest is not poaasible'''
'in positive striding highest to lowest is not possible and in negative striding lowest to highest is not poaasible'
>>> a[7:3:1]
''
>>> a[3:7:1]
'hon '
>>> a[-9:-3:-1]
''
>>> a[-3:-9:-1]
'ruoc n'
>>> '''for a mirror imaging '''
'for a mirror imaging '
>>> a[::-1]
'esruoc nohtyp'
