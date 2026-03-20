from pyedflib import highlevel
from pprint import pprint
import numpy as np

from const import independent_values_headers


def get_svd():
    signals, signal_headers, _ = read()
    signals = get_independent_values(signals, signal_headers)
    t = np.linalg.svd(
        np.array(signals).transpose())
    return t

def get_independent_values(signals, signal_headers):
    return [signals[i]
            for i in range(len(signal_headers))
            if signal_headers[i]["label"] in independent_values_headers]


def read():
    signals, signal_headers, header = highlevel.read_edf('SDLA30_1.edf')
    return signals, signal_headers, header


def main():
    t = get_svd()
    pprint(t.S)
    pprint(t)


if __name__ == "__main__":
    main()
