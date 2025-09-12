time = '1h 45m,360s,25m,30m 120s,2h 60s'
clean = time.replace(',', ' ')
tokens = clean.split(' ')

total = 0
for part in tokens:

    if 'h' in part:
        num = int(part.replace('h', ''))
        minutes = num*60
    elif 'm' in part:
        num = int(part.replace('m', ''))
        minutes = num
    elif 's' in part:
        num = int(part.replace('s', ''))
        minutes = num//60
    total += minutes
print(total)
