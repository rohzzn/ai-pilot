"""Approximate renderer for pptx layout review (no PowerPoint/LibreOffice available in the sandbox).
Draws shapes, wrapped text (Arial metrics), tables and simplified charts at their true positions."""
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from PIL import ImageFont  # noqa: E402
from pptx import Presentation  # noqa: E402
from pptx.util import Emu  # noqa: E402

AR = '/System/Library/Fonts/Supplemental/Arial.ttf'
ARB = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
_f = {}


def tw(t, size, bold):
    k = (size, bold)
    if k not in _f:
        _f[k] = ImageFont.truetype(ARB if bold else AR, int(size * 20))
    return _f[k].getlength(t) / 20


def wrap(text, size, width_pt, bold):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split(' '):
            t = (cur + ' ' + w).strip()
            if tw(t, size, bold) <= width_pt or not cur:
                cur = t
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def emu_in(v):
    return Emu(v).inches


def rgb(c, default='#000000'):
    try:
        return '#' + str(c.rgb)
    except Exception:
        return default


def draw_tf(ax, tf, x, y, w, h, H):
    ml = emu_in(tf.margin_left or 91440)
    mt = emu_in(tf.margin_top or 45720)
    mr = emu_in(tf.margin_right or 91440)
    yy = y + mt
    for p in tf.paragraphs:
        runs = p.runs
        if not runs:
            continue
        size = runs[0].font.size.pt if runs[0].font.size else 18
        bold = bool(runs[0].font.bold)
        col = '#000000'
        try:
            col = '#' + str(runs[0].font.color.rgb)
        except Exception:
            pass
        text = ''.join(r.text for r in runs)
        bullet = p._p.pPr is not None and p._p.pPr.find('{http://schemas.openxmlformats.org/drawingml/2006/main}buChar') is not None
        indent = 0.22 if bullet else 0
        lines = wrap(text, size, (w - ml - mr - indent) * 72, bold)
        for k, ln in enumerate(lines):
            if bullet and k == 0:
                ax.text(x + ml, H - (yy + size * 0.9 / 72), '•', fontsize=size * 0.72, color=col, family='Arial',
                        va='baseline')
            align = p.alignment
            if align is not None and int(align) == 2:  # center
                ax.text(x + w / 2, H - (yy + size * 0.9 / 72), ln, fontsize=size * 0.72, color=col, family='Arial',
                        weight='bold' if bold else 'normal', va='baseline', ha='center')
            elif align is not None and int(align) == 3:  # right
                ax.text(x + w - mr, H - (yy + size * 0.9 / 72), ln, fontsize=size * 0.72, color=col, family='Arial',
                        weight='bold' if bold else 'normal', va='baseline', ha='right')
            else:
                ax.text(x + ml + indent, H - (yy + size * 0.9 / 72), ln, fontsize=size * 0.72, color=col, family='Arial',
                        weight='bold' if bold else 'normal', va='baseline')
            yy += size * 1.2 / 72
        sa = p.space_after.pt if p.space_after is not None else 0
        yy += sa / 72
    if yy > y + h + 0.02:
        ax.add_patch(Rectangle((x, H - (y + h)), w, h, fill=False, ec='red', lw=2))


def render(path, outprefix):
    prs = Presentation(path)
    W = emu_in(prs.slide_width)
    H = emu_in(prs.slide_height)
    for si, slide in enumerate(prs.slides, 1):
        fig = plt.figure(figsize=(W, H), dpi=80)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, W)
        ax.set_ylim(0, H)
        ax.axis('off')
        ax.add_patch(Rectangle((0, 0), W, H, color='white'))
        for shp in slide.shapes:
            x, y, w, h = emu_in(shp.left), emu_in(shp.top), emu_in(shp.width), emu_in(shp.height)
            if shp.shape_type == 9 or shp.has_text_frame is False and getattr(shp, 'is_connector', False):
                ax.plot([x, x + w], [H - y, H - (y + h)], color='#A6A6A6', lw=0.8)
                continue
            if shp.has_chart:
                ch = shp.chart
                ax.add_patch(Rectangle((x, H - (y + h)), w, h, fill=False, ec='#999999', lw=0.8, ls='--'))
                ttl = ch.chart_title.text_frame.text if ch.has_title else ''
                ax.text(x + w / 2, H - (y + 0.2), ttl, ha='center', fontsize=10, weight='bold', family='Arial')
                try:
                    plot = ch.plots[0]
                    cats = list(plot.categories)
                    sers = list(plot.series)
                    vals = [list(sv.values) for sv in sers]
                    n = len(cats)
                    allv = [v for vs in vals for v in vs if v is not None]
                    vmax = max(allv) if allv else 1
                    ctype = str(ch.chart_type)
                    px, py, pw, ph = x + 0.6, y + 0.55, w - 1.0, h - 1.2
                    if 'BAR' in ctype and 'COLUMN' not in ctype:
                        bh = ph / max(n, 1)
                        for k, c in enumerate(cats):
                            v = vals[0][k] or 0
                            yb = py + k * bh
                            ax.add_patch(Rectangle((px + 1.6, H - (yb + bh * 0.8)), (pw - 2.8) * v / vmax, bh * 0.7,
                                                   color='#2A7F8E'))
                            ax.text(px + 1.55, H - (yb + bh * 0.5), str(c)[:30], ha='right', va='center', fontsize=7,
                                    family='Arial')
                    elif 'LINE' in ctype:
                        cols = ['#2A7F8E', '#1F3A5F', '#A6A6A6']
                        lo = min(allv) * 0.9
                        for k, vs in enumerate(vals):
                            xs = [px + pw * j / max(n - 1, 1) for j in range(n)]
                            ys = [H - (py + ph - ph * ((v or 0) - lo) / (vmax - lo + 1e-9)) for v in vs]
                            ax.plot(xs, ys, color=cols[k % 3], lw=2)
                    else:
                        gw = pw / max(n, 1)
                        ns = len(vals)
                        for k in range(n):
                            base = 0
                            for j, vs in enumerate(vals):
                                v = vs[k] or 0
                                if 'STACKED' in ctype:
                                    if j > 0:
                                        ax.add_patch(Rectangle((px + k * gw + gw * 0.2, H - (py + ph) + ph * base / vmax),
                                                               gw * 0.6, ph * v / vmax,
                                                               color=['#ffffff', '#1F3A5F', '#2A7F8E', '#B03A2E'][j]))
                                    base += v
                                else:
                                    bw = gw * 0.8 / ns
                                    ax.add_patch(Rectangle((px + k * gw + gw * 0.1 + j * bw, H - (py + ph)), bw * 0.95,
                                                           ph * v / vmax, color=['#A6A6A6', '#1F3A5F'][j % 2]))
                            ax.text(px + k * gw + gw / 2, H - (py + ph + 0.18), str(cats[k])[:22], ha='center', fontsize=7,
                                    family='Arial')
                except Exception as e:  # noqa
                    ax.text(x + 0.2, H - (y + 0.5), f'chart ({e})', fontsize=7)
                continue
            if shp.has_table:
                tb = shp.table
                yy = y
                for r_i, row in enumerate(tb.rows):
                    xx = x
                    # estimate row height from content
                    hts = []
                    for c_i, cell in enumerate(row.cells):
                        cw = emu_in(tb.columns[c_i].width)
                        lines = 0
                        for p in cell.text_frame.paragraphs:
                            if p.runs:
                                sz = p.runs[0].font.size.pt if p.runs[0].font.size else 12
                                lines += len(wrap(''.join(r.text for r in p.runs), sz, (cw - 0.2) * 72, bool(p.runs[0].font.bold)))
                        hts.append(lines * sz * 1.2 / 72 + 0.1)
                    rh = max(emu_in(row.height), max(hts))
                    for c_i, cell in enumerate(row.cells):
                        cw = emu_in(tb.columns[c_i].width)
                        fc = '#FFFFFF'
                        try:
                            fc = '#' + str(cell.fill.fore_color.rgb)
                        except Exception:
                            pass
                        ax.add_patch(Rectangle((xx, H - (yy + rh)), cw, rh, facecolor=fc, ec='#BFBFBF', lw=0.5))
                        draw_tf(ax, cell.text_frame, xx, yy, cw, rh, H)
                        xx += cw
                    yy += rh
                if yy > y + h + 0.05 or yy > 6.97:
                    ax.add_patch(Rectangle((x, H - yy), emu_in(shp.width), yy - y, fill=False, ec='red', lw=2))
                    ax.text(x, H - yy - 0.15, f'TABLE ENDS AT {yy:.2f} in', color='red', fontsize=9)
                continue
            try:
                if shp.fill.type == 1:
                    ax.add_patch(Rectangle((x, H - (y + h)), w, h, color='#' + str(shp.fill.fore_color.rgb)))
            except Exception:
                pass
            if shp.has_text_frame:
                draw_tf(ax, shp.text_frame, x, y, w, h, H)
        fig.savefig(f'{outprefix}{si:02d}.png', dpi=80)
        plt.close(fig)


if __name__ == '__main__':
    render(sys.argv[1], sys.argv[2])
    print('done')
