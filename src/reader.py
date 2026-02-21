from pyedflib import highlevel
from pprint import pprint


def read():
    signals, signal_headers, header = highlevel.read_edf('SDLA30_1.edf')
    pprint((signals, signal_headers, header))
