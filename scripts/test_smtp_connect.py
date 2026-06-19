import smtplib
import socket

HOST='smtp.gmail.com'
PORT=587

print('Resolving', HOST)
addr = socket.gethostbyname(HOST)
print('Resolved to', addr)

try:
    s = smtplib.SMTP(HOST, PORT, timeout=10)
    print('Connected, banner:', s.getreply())
    s.ehlo()
    print('EHLO ok')
    s.starttls()
    print('STARTTLS ok')
    s.quit()
    print('Quit OK')
except Exception as e:
    import traceback
    traceback.print_exc()
    print('Exception:', e)
