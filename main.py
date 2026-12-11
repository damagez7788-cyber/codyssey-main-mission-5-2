"""실행: python main.py. Ctrl+C/EOF/quit으로 종료한다."""
from policy import ExpiringStore as Store

def main():
    store=Store()
    while True:
        try: line=input('mini-redis> ')
        except (EOFError,KeyboardInterrupt): print(); break
        result=store.execute(line)
        if result=='__EXIT__': break
        if result is not None: print(result)

if __name__=='__main__': main()
