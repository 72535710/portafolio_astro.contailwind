#!/usr/bin/env python3
"""
alarm.py - Simple console alarm
Usage: python alarm.py

The script asks for a time in HH:MM (24-hour) and an optional message.
When the time arrives, it prints the message and tries to play a beep.
"""
import time
import datetime
import sys

try:
    import winsound
except Exception:
    winsound = None


def beep():
    try:
        if winsound:
            winsound.Beep(1000, 700)
        else:
            # fallback: BEL char
            print('\a', end='')
    except Exception:
        print('\a', end='')


def parse_time(s):
    try:
        parts = s.strip().split(':')
        if len(parts) != 2:
            return None
        h = int(parts[0])
        m = int(parts[1])
        now = datetime.datetime.now()
        target = now.replace(hour=h, minute=m, second=0, microsecond=0)
        if target <= now:
            # if time already passed today, set for tomorrow
            target += datetime.timedelta(days=1)
        return target
    except Exception:
        return None


def main():
    print('Alarm script - ingresa la hora en formato HH:MM (24h), por ejemplo 07:30')
    s = input('Hora (HH:MM): ').strip()
    target = parse_time(s)
    if not target:
        print('Formato inválido. Saliendo.')
        sys.exit(1)
    msg = input('Mensaje para mostrar al sonar (opcional): ').strip() or '¡Alarma!'
    delta = (target - datetime.datetime.now()).total_seconds()
    print(f'Alarma programada para {target.strftime("%Y-%m-%d %H:%M:%S")}, en {int(delta)} segundos.')
    try:
        while delta > 0:
            mins = int(delta // 60)
            secs = int(delta % 60)
            print(f'Esperando... {mins}m {secs}s   ', end='\r')
            time.sleep(1)
            delta = (target - datetime.datetime.now()).total_seconds()
        print('\n¡Hora alcanzada!')
        print(msg)
        # Try beep a few times
        for i in range(3):
            beep()
            time.sleep(0.3)
    except KeyboardInterrupt:
        print('\nCancelado por usuario')

if __name__ == '__main__':
    main()
