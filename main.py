import argparse 
import sys

def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    parser.add_argument ( "--input", nargs="*", type=int, default=[] )
    parser.add_argument("--trace",action="store_true")
    return parser.parse_args()                   