"""Windows Bluetooth serial receiver. Python 3.10+; pyserial required."""
import argparse, ctypes, time
import serial
KEYS=[0x57,0x53,0x41,0x44,0x10,0x20,0x46,0x51,0x52,0x4D,0x26,None,None,0x20,0x45,0x1B]
user=ctypes.windll.user32
held=set()
mouse={11:False,12:False}
def apply(mask,x=0,y=0):
    desired={k for i,k in enumerate(KEYS) if k is not None and mask&(1<<i)}
    for k in held-desired:user.keybd_event(k,0,2,0)
    for k in desired-held:user.keybd_event(k,0,0,0)
    held.clear();held.update(desired)
    for bit,down,up in [(11,8,16),(12,2,4)]:
        state=bool(mask&(1<<bit))
        if state!=mouse[bit]:user.mouse_event(down if state else up,0,0,0,0);mouse[bit]=state
    if x or y:user.mouse_event(1,x,y,0,0)
def main():
    p=argparse.ArgumentParser();p.add_argument('port');a=p.parse_args()
    try:
        with serial.Serial(a.port,115200,timeout=.05) as s:
            buf=bytearray();last=time.monotonic()
            while True:
                buf.extend(s.read(s.in_waiting or 1))
                if len(buf)>4096:buf.clear()
                while b'\n' in buf:
                    line,_,rest=buf.partition(b'\n');buf=bytearray(rest)
                    try:
                        m,x,y=map(int,line.split(b','))
                        if not (0<=m<=65535 and -15<=x<=15 and -15<=y<=15):continue
                    except ValueError:continue
                    apply(m,x,y);last=time.monotonic()
                if time.monotonic()-last>.25:apply(0)
    finally:apply(0)
if __name__=='__main__':main()
