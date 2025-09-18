import

import datetime

import datetime

import datetime
# Se crea un objeto de tipo time
hora = datetime.time()
# Se imprime la hora almacenada
print(hora)

import datetime
# Se crea un objeto de tipo time
hora = datetime.time()
# Se imprime la hora almacenada
print(hora)

00:00:00

import datetime
# Se crea un objeto de tipo time
hora = datetime.time(14, 30, 20, 7577)
# Se imprime la hora almacenada
print(hora)

import datetime
# Se crea un objeto de tipo time
hora = datetime.time(14, 30, 20, 7577)
# Se imprime la hora almacenada
print(hora)

14:30:20.007577

hora = datetime.time(14, 30, 20)

hora = datetime.time(14, 30, 20)

14:30:20

print()

import datetime
# Se crea un objeto de tipo time
hora = datetime.time(14, 30, 20, 656)
# Se imprimen varios de sus atributos
print(f"Hora: {hora.hour}")
print(f"Minutos: {hora.minute}")
print(f"Segundos: {hora.second}")
print(f"Microsegundos: {hora.microsecond}")

import datetime
# Se crea un objeto de tipo time
hora = datetime.time(14, 30, 20, 656)
# Se imprimen varios de sus atributos
print(f"Hora: {hora.hour}")
print(f"Minutos: {hora.minute}")
print(f"Segundos: {hora.second}")
print(f"Microsegundos: {hora.microsecond}")

Hora: 14
Minutos: 30
Segundos: 20
Microsegundos: 656

import datetime
# Se crea un objeto de tipo date
fecha = datetime.date(2027, 12, 20)
# Se imprime la fecha almacenada
print(fecha)

import datetime
# Se crea un objeto de tipo date
fecha = datetime.date(2027, 12, 20)
# Se imprime la fecha almacenada
print(fecha)

2027-12-20

import datetime
#Se crea un objeto de tipo date
fecha = datetime.date(2027,12,20)
#Se imprime la fecha almacenada
print(f"Año: {fecha.year}")
print(f"Mes: {fecha.month}")
print(f"Día: {fecha.day}")

import datetime
#Se crea un objeto de tipo date
fecha = datetime.date(2027,12,20)
#Se imprime la fecha almacenada
print(f"Año: {fecha.year}")
print(f"Mes: {fecha.month}")
print(f"Día: {fecha.day}")

Año: 2027
Mes: 12
Día: 20

import datetime
#Se crea un objeto de tipo date y se obtiene la fecha del día
fecha_hoy = datetime.date.today()
#Se imprime la fecha almacenada
print(fecha_hoy)

import datetime
#Se crea un objeto de tipo date y se obtiene la fecha del día
fecha_hoy = datetime.date.today()
#Se imprime la fecha almacenada
print(fecha_hoy)

2024-02-27

import datetime
# Se obtiene la hora y fecha en la ejecución
hora_actual = datetime.datetime.now()
# Se imprime la hora y fecha almacenadas
print(hora_actual)

import datetime
# Se obtiene la hora y fecha en la ejecución
hora_actual = datetime.datetime.now()
# Se imprime la hora y fecha almacenadas
print(hora_actual)

2024-02-27 15:56:56.796555

from datetime import datetime
fecha_actual = datetime.now()
print(fecha_actual)

from datetime import datetime
fecha_actual = datetime.now()
print(fecha_actual)

2024-02-27 16:15:06.755516

from datetime import datetime
fecha_actual = datetime.now()
fecha_formateada = fecha_actual.strftime("%A, %dth %B %Y")
print(fecha_formateada)

from datetime import datetime
fecha_actual = datetime.now()
fecha_formateada = fecha_actual.strftime("%A, %dth %B %Y")
print(fecha_formateada)

Tuesday, 27th February 2024

import datetime
import locale
locale.setlocale(locale.LC_ALL, "es")
fecha_ahora = datetime.datetime.now()
fecha_formateada = fecha_ahora.strftime("%A, %d de %B de %Y a las %H:%M").capitalize()
print(fecha_formateada)

import datetime
import locale
locale.setlocale(locale.LC_ALL, "es")
fecha_ahora = datetime.datetime.now()
fecha_formateada = fecha_ahora.strftime("%A, %d de %B de %Y a las %H:%M").capitalize()
print(fecha_formateada)

Martes, 27 de febrero de 2024 a las 16:24