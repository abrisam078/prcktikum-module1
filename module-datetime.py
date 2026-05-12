from datetime import datetime, date

print(datetime.now())
print(datetime.today())

now = datetime.now()
print(now.strftime("%D-%m-%y"))
