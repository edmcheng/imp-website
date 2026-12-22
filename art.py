"""Original line art: icons, animated illustrations and diagrams (inline SVG + HTML labels)."""

def T(en, zh, id_):
    return f'<span lang="en">{en}</span><span lang="zh">{zh}</span><span lang="id">{id_}</span>'

# 48x48 line icons
I = {
 "specialist": '<path d="M13 6v13a9 9 0 0 0 18 0V6M9 6h8M27 6h8M22 28v4a8 8 0 0 0 16 0v-3"/><circle cx="38" cy="25" r="4"/>',
 "screening": '<rect x="10" y="9" width="28" height="33" rx="3"/><path d="M18 9V6h12v3M16 21l3 3 5-6M16 33l3 3 5-6M28 22h5M28 34h5"/>',
 "wellness": '<path d="M24 42C10 34 8 20 10 10c12 0 27 5 27 19 0 8-6 13-13 13zM24 42C24 30 20 22 14 16"/>',
 "travel": '<path d="M6 27l36-17-12 30-7-12-17-1zM23 28l19-18"/>',
 "retainer": '<circle cx="17" cy="15" r="6"/><circle cx="33" cy="19" r="5"/><path d="M6 40c0-9 5-14 11-14s11 5 11 14M28 29c7-2 14 2 14 11"/>',
 "compass": '<circle cx="24" cy="24" r="18"/><path d="M31 17l-4 10-10 4 4-10z"/>',
 "heart": '<path d="M24 40C4 27 8 9 18 10c3 0 5 2 6 5 1-3 3-5 6-5 10-1 14 17-6 30zM9 25h9l3-6 5 11 3-5h9"/>',
 "cancer": '<path d="M17 43l11-20c4-7 6-17-4-18-10 1-8 11-4 18l11 20"/>',
 "bone": '<path d="M16 26l10-10c-3-6 5-12 9-7 1 2 0 3 1 4s2 0 4 1c5 4-1 12-7 9L23 33c3 6-5 12-9 7-1-2 0-3-1-4s-2 0-4-1c-5-4 1-12 7-9z"/>',
 "brain": '<path d="M23 9c-6-4-13 0-12 6-6 2-6 11-1 13-2 6 5 12 13 9zM25 9c6-4 13 0 12 6 6 2 6 11 1 13 2 6-5 12-13 9zM15 20c3 0 5 2 5 5M33 20c-3 0-5 2-5 5"/>',
 "digest": '<path d="M19 6v10c0 5-9 6-9 16 0 7 6 10 13 9 11-1 17-9 16-18-1-7-7-9-12-6-3 2-4 0-3-4l1-7"/>',
 "family": '<circle cx="18" cy="11" r="6"/><path d="M8 42l5-20h10l5 20M13 33h10"/><circle cx="35" cy="24" r="4"/><path d="M29 42v-6c0-9 12-9 12 0v6"/>',
 "shield": '<path d="M24 5l16 6v12c0 10-7 17-16 20C15 40 8 33 8 23V11zM16 24l6 6 11-12"/>',
 "lab": '<path d="M18 6h12M20 6v13L9 38c-2 3 0 5 3 5h24c3 0 5-2 3-5L28 19V6M14 31h20"/>',
 "moon": '<path d="M30 6C16 8 8 19 12 31s20 15 30 4c-14 3-24-13-12-29zM34 11h7l-7 8h7"/>',
 "apple": '<path d="M24 15c-6-6-16-2-15 10 1 10 9 20 15 16 6 4 14-6 15-16 1-12-9-16-15-10zM24 15c0-5 3-9 8-9"/>',
 "doc": '<path d="M12 5h17l9 9v29H12zM29 5v9h9M18 24h14M18 31h14M18 38h8"/>',
 "you": '<circle cx="24" cy="15" r="8"/><path d="M9 43c0-11 7-16 15-16s15 5 15 16"/>',
 "hospital": '<path d="M9 43V13h30v30M4 43h40M24 18v10M19 23h10M20 43v-8h8v8"/>',
}

def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 48 48" aria-hidden="true">{I[name]}</svg>'

def _at(name, x, y, s):
    return f'<g transform="translate({x-24*s} {y-24*s}) scale({s})">{I[name]}</g>'

def hero():
    """One coordinator in the middle, five services around it, with signals travelling along the links."""
    pts = [(260, 62), (448, 199), (376, 420), (144, 420), (72, 199)]
    names = ["specialist", "screening", "wellness", "travel", "retainer"]
    s = '<svg class="heroart" viewBox="0 0 520 500" aria-hidden="true"><circle class="ring spin" cx="260" cy="255" r="196"/><circle class="ring" cx="260" cy="255" r="112"/>'
    for i, (x, y) in enumerate(pts):
        d = f"M260 255L{x} {y}"
        s += f'<path class="link" d="{d}"/><path class="pulse" style="animation-delay:-{i*.8}s" pathLength="100" d="{d}"/>'
    s += '<circle class="halo" cx="260" cy="255" r="70"/><circle class="core" cx="260" cy="255" r="62"/><image href="assets/monogram-gold.svg" x="212" y="207" width="96" height="96"/>'
    for i, ((x, y), n) in enumerate(zip(pts, names)):
        s += f'<g class="node" style="animation-delay:-{i*1.3}s"><circle cx="{x}" cy="{y}" r="42"/>{_at(n, x, y, 1)}</g>'
    return s + "</svg>"

def hub():
    """Who does what: You <-> I Medical Partners <-> Licensed providers."""
    def node(ic, title, sub, cls=""):
        return f'<div class="pnode {cls}">{icon(ic)}<h3>{T(*title)}</h3><p>{T(*sub)}</p></div>'
    def arrow(label):
        return f'<div class="pipe"><i></i><i class="back"></i><span>{T(*label)}</span></div>'
    return ('<div class="flow reveal">'
        + node("you", ("You", "您", "Anda"), ("Choose the provider and programme, approve fees, give your doctors accurate information.", "选择机构与计划、确认费用，并向医生提供准确信息。", "Memilih penyedia dan program, menyetujui biaya, serta memberi informasi akurat kepada dokter."))
        + arrow(("Requests &amp; approvals", "需求与确认", "Permintaan &amp; persetujuan"))
        + node("compass", ("I Medical Partners", "I Medical Partners", "I Medical Partners"), ("Scheduling, documents, travel logistics, programme administration, one point of contact.", "排期、文件、行程事务、项目行政，统一联络。", "Penjadwalan, dokumen, logistik perjalanan, administrasi, satu titik kontak."), "mid")
        + arrow(("Bookings &amp; documents", "预约与文件", "Pemesanan &amp; dokumen"))
        + node("hospital", ("Licensed providers", "持牌医疗机构", "Penyedia berlisensi"), ("Diagnosis, medical advice, tests, treatment, consent and medical records.", "诊断、医疗建议、检查、治疗、知情同意与病历。", "Diagnosis, nasihat medis, tes, pengobatan, persetujuan, dan rekam medis."))
        + "</div>")

def journey(steps):
    icons = ["doc", "specialist", "screening", "travel", "shield"]
    s = '<ol class="journey reveal">'
    for i, (a, b) in enumerate(steps):
        s += f'<li style="--i:{i}"><div class="dot">{icon(icons[i])}</div><span class="num">{i+1:02d}</span><h3>{T(*a)}</h3><p>{T(*b)}</p></li>'
    return s + "</ol>"
