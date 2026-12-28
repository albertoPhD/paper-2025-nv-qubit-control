"""Check the archived Fig. 5 time relation and three spin population traces."""
from io import TextIOWrapper
from pathlib import Path
from zipfile import ZipFile
import csv


def check():
    with ZipFile(Path(__file__).with_name('figure-data.zip')) as z:
        files = [p for p in z.namelist() if p.endswith('characteristic_times.csv')
                 or '/quantum_state_evolutions' in p]
        if len(files) != 4:
            raise ValueError('Missing tables')
        for p in files:
            times = 'characteristic' in p
            with z.open(p) as stream:
                rows = csv.reader(TextIOWrapper(stream,encoding='utf8'))
                next(rows)
                errors = []
                for row in rows:
                    a,b,c = map(float,row[1:4])
                    errors.append(abs(a-b-c) if times else abs(a+b+c-1))
                print(p.split('/')[-1],len(errors),max(errors))
                if max(errors) > 3e-6:
                    raise ValueError('Residual exceeds expected rounding error')


if __name__ == '__main__':
    check()
