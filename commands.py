"""6개 기본 명령. 응답 인용은 JSON 문자열 표기로 이스케이프한다."""
import json
import shlex
from hash_map import HashMap

def integer(value): return f'(integer) {value}'
def quoted(value): return json.dumps(value,ensure_ascii=False)
def arity(cmd): return f"(error) ERR wrong number of arguments for '{cmd}' command"

class Store:
    def __init__(self): self.values=HashMap()
    def before_command(self): pass
    def set_value(self,key,value): self.values.put(key,value); return 'OK'
    def get_value(self,key):
        value=self.values.get(key)
        return '(nil)' if value is None else quoted(value)
    def delete_value(self,key): return self.values.delete(key)
    def execute(self,line):
        self.before_command()
        try: args=shlex.split(line)
        except ValueError: return '(error) ERR invalid quoted string'
        if not args: return None
        original=args[0]; cmd=original.upper()
        if cmd=='EXIT' or cmd=='QUIT':
            return '__EXIT__' if len(args)==1 else arity(original)
        if cmd=='SET':
            if len(args)!=3: return arity(original)
            return self.set_value(args[1],args[2])
        if cmd=='GET':
            if len(args)!=2: return arity(original)
            return self.get_value(args[1])
        if cmd=='DEL':
            if len(args)!=2: return arity(original)
            return integer(int(self.delete_value(args[1])))
        if cmd=='EXISTS':
            if len(args)!=2: return arity(original)
            return integer(int(self.values.contains(args[1])))
        if cmd=='DBSIZE':
            if len(args)!=1: return arity(original)
            return integer(len(self.values))
        if cmd=='KEYS':
            if len(args)!=1: return arity(original)
            result=[]
            for i,(key,_) in enumerate(self.values.items(),1): result.append(f'{i}) {quoted(key)}')
            return '\n'.join(result) if result else '(empty array)'
        return self.extra_command(cmd,original,args)
    def extra_command(self,cmd,original,args): return f"(error) ERR unknown command '{original}'"
