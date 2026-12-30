import re
import argparse 
import sys
from loader import load_program,LoadError
from cpu import run_cpu
class CLIParser(argparse.ArgumentParser):
    def error(self,message):
        print(f"Error (line 0): {message}",file=sys.stderr)
        sys.exit(1)

def parse_arguments():
    parser = CLIParser()
    parser.add_argument("filename")
    parser.add_argument ( "--input", nargs="*", type=int, default=[] )
    parser.add_argument("--trace",action="store_true")
    return parser.parse_args()                   
def validate_input (values):
    for value in values:
        if not -32768  <= value <= 32767:
            raise ValueError("Input value out of range")


def main():
    args = parse_arguments()
    try:
        validate_input(args.input)
        with open(args.filename,"r")  as file:
            source_text = file.read()
        memory ,symbol_table, cleaned = load_program(source_text)   
        trace_list = run_cpu(memory,args.input,cleaned,args.trace)  
        if args.trace:
            for step,pc_before, instucton,ac,pc_after,printed in trace_list:
                original = cleaned[pc_before][1]

                if "," in original:
                    original = original.split(",",1)[1].strip()


                print(f"{pc_before:03X} {original:<12} AC={ac}" , file=sys.stderr)     
    except LoadError as e:
        message = str(e)
        match = re.match(r"Line\s+(\d+)\s*:\s*(.*)",message)
        if match:
            print(f"Error (line {match.group(1)}): {match.group(2)}",file=sys.stderr)
        else :
            print(f"Error (line 0): {message}",file=sys.stderr)
        sys.exit(1)
    except (ValueError,OSError)as e:
        print (f"Error (line 0): {e}",file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        sys.stdout.flush()
        print (str(e),file=sys.stderr)
        sys.exit(1)      


if __name__== "__main__":
    main()