"""Build an offline interactive figure and its GitHub preview."""
import json
from pathlib import Path
import numpy as np
from nv_control import probabilities, erc_time


def curves(ratio, error):
    d = ratio * (1 + error/100)
    times = np.linspace(0, .5, 501)
    erc = probabilities(times, 1, d)
    selective = probabilities(times, 1, d, 1)
    te, ts = erc_time(1, ratio), np.sqrt(2)/(2*ratio)
    series = [1-erc[:, 0], selective[:, 1], selective[:, 2]]
    labels = [f'{te*1000:.1f} ns', f'{ts*1000:.1f} ns']
    return [np.round(x, 6).tolist() for x in series], labels


def preview():
    data, labels = curves(3, 0)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 440" font-family="sans-serif" fill="#dfebfa">',
           '<rect width="900" height="440" rx="18" fill="#0b1930"/>',
           '<text x="54" y="45" font-size="23" font-weight="bold">NV spin dynamics</text>',
           '<text id="settings" x="846" y="45" text-anchor="end">Drive 3 MHz · Zeeman 1 MHz · Error 0%</text>']
    for n in range(5):
        y = 345-65*n
        svg.append(f'<path d="M74 {y}H844" stroke="#324662"/><text x="60" y="{y+5}" text-anchor="end">{25*n}%</text>')
    for n in range(6):
        svg.append(f'<text x="{74+154*n}" y="371" text-anchor="middle">{100*n}</text>')
    svg.append('<text x="459" y="398" text-anchor="middle">Pulse duration (ns)</text>')
    for i, (line, color, label) in enumerate(zip(data, ['#50e5c0','#ffb55d','#c1acff'],
            ['NV-ERC · P(DQ)', 'Selective · P(+1)', 'Selective · P(−1)'])):
        pts = ' '.join(f'{74+1.54*j:.2f},{345-260*y:.2f}' for j,y in enumerate(line))
        svg.append(f'<polyline id="line{i}" points="{pts}" fill="none" stroke="{color}" stroke-width="3"/>')
        svg.append(f'<text x="{83+i*283}" y="425" fill="{color}" font-weight="bold">{label}</text>')
    return ''.join(svg) + '</svg>'


if __name__ == '__main__':
    figure = preview()
    Path('preview.svg').write_text(figure, encoding='utf8')
    grid = [[curves(r, e) for e in range(-10,11)] for r in [2, 2.5, 3, 3.5, 4, 4.5, 5]]
    page = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NV pulse explorer</title>
<style>body{margin:5vh auto;max-width:960px;padding:0 4%;background:#061022;color:#e0eeff;font:17px/1.5 system-ui}label{display:inline-block;margin:0 2em 1em 0}input{accent-color:#50e5c0;display:block;width:230px}output{color:#50e5c0}svg{width:100%}</style>
<h1>NV pulse explorer</h1>
<label>Nominal drive <output id="drive"></output><input id="r" type="range" min="0" max="6" value="2"></label>
<label>Amplitude error <output id="err"></output><input id="e" type="range" min="-10" max="10" value="0"></label>
""" + figure + """<p id="timing"></p>
<p>Both pulses begin in |0⟩. The green curve counts both spin projections. Orange and violet resolve the two projections under a frequency-selective drive. Durations use the nominal calibration.</p>
<script>
const data = """ + json.dumps(grid, separators=(',',':')) + """;
const get = id => document.getElementById(id);
function update(){
  const i=+get('r').value, e=+get('e').value, d=2+i/2;
  const [lines,t]=data[i][e+10];
  get('drive').value=d+' MHz'; get('err').value=e+'%';
  get('settings').textContent='Actual drive '+(d*(1+e/100)).toFixed(3)+' MHz · Zeeman 1 MHz';
  get('timing').textContent='Nominal NV-ERC duration '+t[0]+' · Selective π duration '+t[1];
  lines.forEach((line,k)=>get('line'+k).setAttribute('points',line.map((y,j)=>(74+1.54*j)+','+(345-260*y)).join(' ')));
}
document.oninput=update; update();
</script></html>"""
    Path('explorer.html').write_text(page, encoding='utf8')
