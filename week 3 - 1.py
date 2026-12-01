kwh = float(input('Electricity in kWh? '))
electricity = kwh * 0.89
balloon = electricity / 0.050
balloon = round(balloon)
if balloon < 1.5:
    print(f'{int(balloon)} balloon')
else:
    print(f'{int(balloon)} balloons')

