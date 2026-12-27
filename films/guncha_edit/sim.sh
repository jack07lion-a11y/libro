#!/bin/bash
# hamma sahna, 4 ta alohida jarayon
cd "$(dirname "$0")"; export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for i in 0 1 2 3; do python3 sim.py $(python3 -c "print(','.join(str(x) for x in range($i,20,4)))") & done; wait
