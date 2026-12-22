#!/usr/bin/env python3
"""Builds public/*.html. Every visible string is (English, Simplified Chinese, Bahasa Indonesia)."""
import pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import art

OUT = pathlib.Path(__file__).parent / "public"
LEGAL = "I Medical Partners Pte Ltd"
UEN = "202536263W"


def T(en, zh, id_):
    return f'<span lang="en">{en}</span><span lang="zh">{zh}</span><span lang="id">{id_}</span>'


def p(t, cls=""):
    return f'<p class="{cls}">{T(*t)}</p>'


def eyebrow(t):
    return p(t, "eyebrow")


def cards(items, cols=3, numbered=False, icons=()):
    out = f'<div class="grid g{cols}">'
    for i, (title, body) in enumerate(items, 1):
        n = f'<span class="num">{i:02d}</span>' if numbered else ""
        ic = art.icon(icons[i-1]) if icons else ""
        out += f'<article class="card reveal">{ic}{n}<h3>{T(*title)}</h3><p>{T(*body)}</p></article>'
    return out + "</div>"


def section(inner, kind=""):
    return f'<section class="{kind}"><div class="wrap">{inner}</div></section>'


def head(e, title, lead=None, tag="h2"):
    return f'<header class="shead">{eyebrow(e)}<{tag}>{T(*title)}</{tag}>{p(lead, "lead") if lead else ""}</header>'


def hero(e, title, lead):
    return f'<section class="hero small"><div class="wrap">{head(e, title, lead, "h1")}</div></section>'


def cta():
    return section(
        head(("Confidential inquiry", "保密咨询", "Pertanyaan rahasia"),
             ("Tell us what you need arranged", "告诉我们您需要安排什么", "Sampaikan apa yang perlu kami atur"),
             ("Share a few practical details. Please do not send medical records at this stage.",
              "只需提供几项基本信息。现阶段请勿发送任何病历资料。",
              "Cukup beberapa informasi praktis. Mohon jangan kirim rekam medis pada tahap ini."))
        + f'<p class="actions"><a class="btn gold" href="inquiry.html">{T("Make an inquiry", "提交咨询", "Kirim pertanyaan")}</a>'
          '</p>',
        "dark")


SERVICES = [
    ("specialist", ("Local Specialist Access", "本地专科就诊安排", "Akses Dokter Spesialis di Singapura"),
     ("Help in identifying an appropriate specialist discipline and arranging appointments and second opinions in Singapore.",
      "协助了解合适的专科方向，并安排在新加坡的就诊与第二诊疗意见。",
      "Membantu menentukan bidang spesialis yang sesuai serta mengatur janji temu dan pendapat kedua di Singapura."),
     [("Appointment requests and scheduling", "预约申请与时间安排", "Permintaan dan penjadwalan janji temu"),
      ("Second-opinion coordination", "第二诊疗意见协调", "Koordinasi pendapat kedua"),
      ("Referral letters and document logistics", "转介信与文件流转", "Surat rujukan dan pengurusan dokumen"),
      ("Hospital admission arrangements", "住院手续安排", "Pengaturan rawat inap")]),
    ("screening", ("Executive Health Screening", "高管健康筛查", "Pemeriksaan Kesehatan Eksekutif"),
     ("Coordination of screening packages with licensed providers, with preparation and follow-up appointments managed for you.",
      "与持牌机构协调健康筛查项目，并为您打理检前准备与后续复诊预约。",
      "Koordinasi paket pemeriksaan dengan penyedia berlisensi, termasuk persiapan dan janji tindak lanjut."),
     [("Comparison of screening package contents", "筛查项目内容对比", "Perbandingan isi paket pemeriksaan"),
      ("Preparation instructions from the provider", "转达机构的检前须知", "Petunjuk persiapan dari penyedia"),
      ("Scheduling around your calendar", "配合您的行程排期", "Jadwal menyesuaikan agenda Anda"),
      ("Follow-up appointments where a doctor advises", "按医生建议安排复诊", "Janji lanjutan bila disarankan dokter")]),
    ("wellness", ("Wellness & Longevity Programmes", "健康与长寿养护计划", "Program Kesehatan &amp; Longevity"),
     ("Structured programmes drawn from partner providers in preventive health, metabolic and biomarker assessment, sleep, recovery and lifestyle medicine.",
      "由合作机构提供的结构化计划，涵盖预防保健、代谢与生物标志物评估、睡眠、恢复及生活方式医学。",
      "Program terstruktur dari mitra di bidang kesehatan preventif, penilaian metabolik dan biomarker, tidur, pemulihan, serta kedokteran gaya hidup."),
     [("Programme options explained side by side", "并列说明各项计划内容", "Pilihan program dijelaskan berdampingan"),
      ("Assessment and session scheduling", "评估与课程排期", "Penjadwalan penilaian dan sesi"),
      ("Fees and partner arrangements disclosed", "披露费用与合作安排", "Biaya dan kerja sama mitra diungkapkan"),
      ("Suitability decided by the treating professional", "适用性由接诊专业人员决定", "Kesesuaian ditentukan tenaga profesional")]),
    ("travel", ("International Patient Travel", "国际患者就医行程", "Perjalanan Pasien Internasional"),
     ("Logistics for patients and families travelling to Singapore or within the region for care.",
      "为前来新加坡或在区域内就医的患者及家属打理行程事务。",
      "Pengaturan logistik bagi pasien dan keluarga yang bepergian ke Singapura atau di kawasan untuk perawatan."),
     [("Appointment sequencing before arrival", "抵达前的就诊排程", "Urutan janji temu sebelum kedatangan"),
      ("Medical visa documentation support", "医疗签证文件协助", "Bantuan dokumen visa medis"),
      ("Accommodation and local transport", "住宿与本地交通", "Akomodasi dan transportasi lokal"),
      ("Interpreter arrangements on request", "按需安排翻译", "Penerjemah sesuai permintaan")]),
    ("retainer", ("Corporate &amp; Family Retainers", "企业与家庭常年服务", "Retainer Korporat &amp; Keluarga"),
     ("A standing point of contact for companies and families who want ongoing coordination.",
      "为需要长期协调服务的企业与家庭提供固定联络人。",
      "Satu titik kontak tetap bagi perusahaan dan keluarga yang memerlukan koordinasi berkelanjutan."),
     [("A named coordinator", "指定专属协调员", "Koordinator yang ditunjuk"),
      ("Annual screening calendar", "年度筛查日历", "Kalender pemeriksaan tahunan"),
      ("Appointments for covered members", "为受保成员安排就诊", "Janji temu bagi anggota terdaftar"),
      ("Scope and fees agreed in writing", "服务范围与费用书面约定", "Lingkup dan biaya disepakati tertulis")]),
]

STEPS = [
    (("Inquiry", "提出咨询", "Pertanyaan"), ("You tell us the type of help you need, your timing and how to reach you. No medical records are needed.", "告诉我们您需要哪类协助、时间安排和联络方式，无需提供病历。", "Sampaikan jenis bantuan, waktu, dan cara menghubungi Anda. Rekam medis tidak diperlukan.")),
    (("Scoping call", "需求沟通", "Panggilan awal"), ("A coordinator confirms what is to be arranged and explains what we can and cannot do.", "协调员确认需安排的事项，并说明我们能做与不能做的范围。", "Koordinator memastikan apa yang perlu diatur serta menjelaskan batas layanan kami.")),
    (("Written proposal", "书面方案", "Proposal tertulis"), ("You receive the proposed steps, our fees, third-party charges and any partner arrangement, for your approval.", "您会收到拟定步骤、我方费用、第三方收费及任何合作安排，经您确认后执行。", "Anda menerima rencana langkah, biaya kami, biaya pihak ketiga, dan kerja sama mitra untuk disetujui.")),
    (("Coordination", "协调执行", "Koordinasi"), ("We book appointments and manage travel and documents. Clinical decisions rest with your doctors.", "我们预约就诊并处理行程与文件。一切医疗决定由您的医生作出。", "Kami memesan janji temu serta mengurus perjalanan dan dokumen. Keputusan klinis ada pada dokter Anda.")),
    (("Follow-through", "后续跟进", "Tindak lanjut"), ("We arrange review appointments and collect administrative documents such as invoices and reports you authorise.", "安排复诊，并在您授权下收取账单与报告等行政文件。", "Kami mengatur kontrol ulang dan mengumpulkan dokumen administratif seperti tagihan dan laporan atas izin Anda.")),
]

SPECIALTIES = [
    (("Heart &amp; vascular", "心脏与血管", "Jantung &amp; pembuluh darah"), ("Cardiology and related disciplines.", "心脏科及相关专科。", "Kardiologi dan bidang terkait.")),
    (("Cancer care", "肿瘤诊疗", "Perawatan kanker"), ("Medical, surgical and radiation oncology.", "肿瘤内科、外科与放射治疗。", "Onkologi medis, bedah, dan radiasi.")),
    (("Bone, joint &amp; spine", "骨骼、关节与脊柱", "Tulang, sendi &amp; tulang belakang"), ("Orthopaedics, spine and sports medicine.", "骨科、脊柱与运动医学。", "Ortopedi, tulang belakang, dan kedokteran olahraga.")),
    (("Brain &amp; nerves", "脑与神经", "Otak &amp; saraf"), ("Neurology and neurosurgery.", "神经内科与神经外科。", "Neurologi dan bedah saraf.")),
    (("Digestive health", "消化系统", "Pencernaan"), ("Gastroenterology, hepatology and colorectal care.", "胃肠、肝病与结直肠科。", "Gastroenterologi, hepatologi, dan kolorektal.")),
    (("Women’s &amp; children’s health", "妇儿健康", "Kesehatan wanita &amp; anak"), ("Obstetrics, gynaecology and paediatrics.", "产科、妇科与儿科。", "Obstetri, ginekologi, dan pediatri.")),
]
PARTNERS = [
    (("Preventive health", "预防保健", "Kesehatan preventif"), ("Screening and risk review with licensed providers.", "持牌机构的筛查与风险评估。", "Pemeriksaan dan tinjauan risiko oleh penyedia berlisensi.")),
    (("Metabolic &amp; biomarker", "代谢与生物标志物", "Metabolik &amp; biomarker"), ("Laboratory assessments interpreted by a qualified professional.", "化验评估，由合资格专业人员解读。", "Penilaian laboratorium yang ditafsirkan tenaga berkualifikasi.")),
    (("Sleep &amp; recovery", "睡眠与恢复", "Tidur &amp; pemulihan"), ("Sleep assessment and structured recovery sessions.", "睡眠评估与结构化恢复课程。", "Penilaian tidur dan sesi pemulihan terstruktur.")),
    (("Nutrition &amp; lifestyle", "营养与生活方式", "Nutrisi &amp; gaya hidup"), ("Dietetic advice and lifestyle medicine programmes.", "营养师建议与生活方式医学计划。", "Konsultasi gizi dan program kedokteran gaya hidup.")),
]

SHOTS = {"specialist": ("consultation", "Illustration: a coordinator and a client arranging an appointment"),
         "screening": ("screening", "Illustration: going through a health screening checklist"),
         "wellness": ("wellness", "Illustration: two older adults walking in a park"),
         "travel": ("arrival", "Illustration: a coordinator welcoming travellers"),
         "retainer": ("family", "Illustration: a coordinator planning care with a family")}
PI = ["shield", "lab", "moon", "apple"]
SI = ["heart", "cancer", "bone", "brain", "digest", "family"]
NAV = [("index", ("Home", "首页", "Beranda")), ("services", ("Services", "服务", "Layanan")),
       ("how-it-works", ("How It Works", "服务流程", "Cara Kerja")), ("specialties", ("Specialties", "专科与合作", "Spesialisasi")),
       ("about", ("About &amp; Governance", "关于与治理", "Tentang &amp; Tata Kelola"))]


def page(slug, title, desc, body):
    nav = "".join(f'<a href="{s}.html"{" aria-current=page" if s == slug else ""}>{T(*l)}</a>' for s, l in NAV)
    doc = f'''<!doctype html>
<html lang="en" data-lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css">
<script src="assets/lang.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="brand" href="index.html"><img src="assets/logo.svg" alt="I Medical Partners" width="151" height="60"></a>
<button class="burger" aria-expanded="false" aria-controls="menu" aria-label="Menu"><i></i><i></i><i></i></button>
<nav id="menu">{nav}<a class="btn" href="inquiry.html">{T("Confidential Inquiry", "保密咨询", "Pertanyaan Rahasia")}</a>
<span class="langs" role="group" aria-label="Language"><button data-set="en">EN</button><button data-set="zh">简体中文</button><button data-set="id">Bahasa Indonesia</button></span></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div class="fcols">
<div><img src="assets/logo-light.svg" alt="I Medical Partners" width="181" height="72">
{p(("Private medical concierge. Wellness &amp; longevity.", "私人医疗礼宾服务 · 健康与长寿养护", "Concierge medis pribadi. Kesehatan &amp; longevity."))}</div>
<div><h4>{T("Contact", "联络", "Kontak")}</h4>
<p>Singapore<br>{T("Contact details coming soon.", "联络方式即将公布。", "Detail kontak segera hadir.")}</p>
{p(("Meetings by appointment.", "会面需预约。", "Pertemuan dengan janji temu."))}</div>
<div><h4>{T("Important", "重要提示", "Penting")}</h4>
{p(("We coordinate care and programme logistics. We do not provide medical diagnosis, treatment or emergency care. In a medical emergency in Singapore, call <a href=\"tel:995\">995</a>.",
    "我们仅协调医疗与项目事务，不提供诊断、治疗或急救服务。在新加坡如遇紧急医疗状况，请拨打 <a href=\"tel:995\">995</a>。",
    "Kami mengoordinasikan perawatan dan logistik program. Kami tidak memberikan diagnosis, pengobatan, atau layanan darurat. Untuk keadaan darurat medis di Singapura, hubungi <a href=\"tel:995\">995</a>."))}</div>
</div>
<p class="legal">© 2026 {LEGAL} · UEN {UEN} · <a href="about.html#privacy">{T("Privacy notice", "隐私声明", "Pemberitahuan privasi")}</a></p>
</div></footer>
<script src="assets/site.js"></script>
</body>
</html>'''
    (OUT / f"{slug}.html").write_text(doc, encoding="utf-8")


# ---------- Home ----------
home = f'''<section class="hero home"><div class="wrap">
{eyebrow(("Private medical concierge · Singapore", "私人医疗礼宾服务 · 新加坡", "Concierge medis pribadi · Singapura"))}
<h1>{T("Your care, carefully arranged.", "您的就医事务，悉心安排。", "Perawatan Anda, diatur dengan saksama.")}</h1>
{p(("I Medical Partners coordinates specialist appointments, health screening, hospital admissions, medical travel and wellness programmes for residents, expatriates and visitors to Singapore.",
    "I Medical Partners 为新加坡居民、外籍人士及来访者协调专科就诊、健康筛查、住院、就医行程与健康养护计划。",
    "I Medical Partners mengoordinasikan janji spesialis, pemeriksaan kesehatan, rawat inap, perjalanan medis, dan program kesehatan bagi penduduk, ekspatriat, dan pengunjung Singapura."), "lead")}
<p class="actions"><a class="btn gold" href="inquiry.html">{T("Start a confidential inquiry", "开始保密咨询", "Mulai pertanyaan rahasia")}</a>
<a class="btn line" href="services.html">{T("View services", "查看服务", "Lihat layanan")}</a></p>
</div>{art.hero()}</section>'''
home += section('<div class="split banner"><div class="reveal">' + head(("For visitors to Singapore", "赴新就医访客", "Bagi pengunjung Singapura"),
    ("Travelling to Singapore for care?", "计划来新加坡就医？", "Datang ke Singapura untuk berobat?"),
    ("We help arrange appointment timing, medical visa documents, accommodation, local transport and interpreters.", "我们协助安排就诊时间、医疗签证文件、住宿、本地交通与翻译。", "Kami membantu mengatur jadwal janji temu, dokumen visa medis, akomodasi, transportasi lokal, dan penerjemah."))
    + f'<p class="actions"><a class="btn" href="services.html#travel">{T("Travel arrangements", "就医行程服务", "Layanan perjalanan")}</a></p></div><div class="reveal"><img class="shot" src="assets/scenes/arrival.svg" alt="Illustration: a coordinator welcoming travellers" width="720" height="480"></div></div>', "tint")
home += section(head(("What we arrange", "服务内容", "Yang kami atur"), ("One point of contact, from first question to follow-up", "从首次咨询到后续跟进，一位联络人", "Satu titik kontak, dari pertanyaan pertama hingga tindak lanjut"))
                + cards([(s[1], s[2]) for s in SERVICES] + [(("Not sure where to start?", "不确定从何开始？", "Belum tahu harus mulai dari mana?"), ("Tell us your timing and how to reach you. A coordinator will confirm what can be arranged.", "告诉我们时间安排和联络方式，协调员会确认可安排的事项。", "Sampaikan waktu dan cara menghubungi Anda. Koordinator akan memastikan apa yang bisa diatur."))], 3, icons=["specialist","screening","wellness","travel","retainer","compass"]) + f'<p class="more"><a href="services.html">{T("All services in detail", "查看全部服务详情", "Rincian semua layanan")} →</a></p>')
home += section(head(("Wellness &amp; Longevity Programmes", "健康与长寿养护计划", "Program Kesehatan &amp; Longevity"),
                     ("Preventive care, organised with the same discipline as specialist care", "以专科就医同样的严谨，安排预防保健", "Perawatan preventif, diatur seteliti perawatan spesialis"),
                     ("We set out what each partner programme includes, what it costs and who delivers it. Participation and suitability are decided with a qualified professional. No programme is a promise of a particular health outcome.",
                      "我们说明每项合作计划的内容、费用与提供方。是否参与及是否适合，须由合资格专业人员判断。任何计划均不承诺特定健康结果。",
                      "Kami menjelaskan isi, biaya, dan penyedia setiap program mitra. Keikutsertaan dan kesesuaian diputuskan bersama tenaga profesional. Tidak ada program yang menjanjikan hasil kesehatan tertentu."))
                + cards(PARTNERS, 4, icons=PI), "tint")
home += section(head(("How it works", "服务流程", "Cara kerja"), ("Five clear steps", "五个清晰步骤", "Lima langkah yang jelas"))
                + art.journey(STEPS))
home += section(head(("A clear boundary", "界限分明", "Batas yang jelas"), ("We coordinate. Your doctors treat.", "我们协调，医生诊治。", "Kami mengatur. Dokter Anda mengobati.")) + art.hub(), "tint")
home += cta()
page("index", "I Medical Partners | Private Medical Concierge, Singapore",
     "Private medical concierge in Singapore coordinating specialist appointments, health screening, admissions, medical travel and wellness programmes.", home)

# ---------- Services ----------
body = hero(("Services", "服务", "Layanan"), ("Coordination, not clinical care", "专注协调，不涉诊疗", "Koordinasi, bukan tindakan medis"),
            ("Five services, used on their own or together. All consultations, tests and treatment are provided by licensed healthcare providers.",
             "五项服务可单独或组合使用。一切问诊、检查与治疗均由持牌医疗机构提供。",
             "Lima layanan yang dapat dipakai terpisah atau digabung. Semua konsultasi, tes, dan pengobatan diberikan oleh penyedia layanan kesehatan berlisensi."))
for i, (anchor, title, desc, points) in enumerate(SERVICES):
    lis = "".join(f"<li>{T(*x)}</li>" for x in points)
    body += f'<section id="{anchor}" class="{"tint" if i % 2 else ""}"><div class="wrap split svc{" flip" if i % 2 else ""}"><div class="reveal"><span class="num">{i+1:02d}</span><h2>{T(*title)}</h2>{p(desc, "lead")}<ul class="ticks">{lis}</ul></div><div class="pic reveal"><img class="shot" src="assets/scenes/{SHOTS[anchor][0]}.svg" alt="{SHOTS[anchor][1]}" width="720" height="480" loading="lazy"></div></div></section>'
page("services", "Services | I Medical Partners", "Specialist access, executive health screening, wellness programmes, international patient travel and retainers.", body + cta())

# ---------- How it works ----------
body = hero(("How it works", "服务流程", "Cara kerja"), ("A calm, documented process", "从容有序，全程留档", "Proses yang tenang dan terdokumentasi"),
            ("You know what happens next, what it costs and who is responsible for each part.", "您清楚下一步是什么、费用多少、各环节由谁负责。", "Anda tahu langkah berikutnya, biayanya, dan penanggung jawab setiap bagian."))
body += section(art.journey(STEPS))
body += section(head(("Who does what", "职责分工", "Pembagian peran"), ("A clear boundary", "界限分明", "Batas yang jelas")) + art.hub(), "tint")
page("how-it-works", "How It Works | I Medical Partners", "The five steps from inquiry to follow-up, and who is responsible for each.", body + cta())

# ---------- Specialties ----------
body = hero(("Specialty &amp; partner categories", "专科与合作类别", "Kategori spesialisasi &amp; mitra"), ("Areas we coordinate", "我们协调的领域", "Bidang yang kami koordinasikan"),
            ("A neutral overview. Listing a category does not endorse any provider or suggest that a service is suitable for you.",
             "以下仅为中立概览。列出某一类别，不代表认可任何机构，亦不表示相关服务适合您。",
             "Gambaran netral. Pencantuman kategori bukan dukungan terhadap penyedia mana pun dan bukan berarti layanan tersebut sesuai untuk Anda."))
body += section(head(("Clinical specialties", "临床专科", "Spesialisasi klinis"), ("Specialist appointments and second opinions", "专科就诊与第二诊疗意见", "Janji spesialis dan pendapat kedua")) + cards(SPECIALTIES, 3, icons=SI))
body += section(head(("Partner tie-up categories", "合作类别", "Kategori kemitraan"), ("Preventive, biomarker, sleep, recovery and nutrition", "预防、生物标志物、睡眠、恢复与营养", "Preventif, biomarker, tidur, pemulihan, dan nutrisi"),
                     ("Details of the providers available in each category, and any fee arrangement with them, are given to you in writing before you decide.",
                      "各类别可选机构的详情及其与我方的费用安排，会在您决定前书面提供。",
                      "Rincian penyedia di tiap kategori, beserta pengaturan biaya dengan mereka, diberikan tertulis sebelum Anda memutuskan.")) + cards(PARTNERS, 4, icons=PI), "tint")
page("specialties", "Specialty & Partner Categories | I Medical Partners", "Neutral overview of clinical specialties and preventive health partner categories.", body + cta())

# ---------- About ----------
def block(anchor, title, paras):
    return f'<section id="{anchor}" class="rule"><div class="wrap split"><h2>{T(*title)}</h2><div>{"".join(p(x) for x in paras)}</div></div></section>'

body = hero(("About &amp; governance", "关于与治理", "Tentang &amp; tata kelola"), ("Discretion and plain dealing", "审慎保密，坦诚相待", "Kerahasiaan dan keterbukaan"),
            ("I Medical Partners is a private medical concierge company incorporated in Singapore.", "I Medical Partners 是一家在新加坡注册成立的私人医疗礼宾公司。", "I Medical Partners adalah perusahaan concierge medis pribadi yang berbadan hukum di Singapura."))
body += section(art.hub(), "tint")
body += block("role", ("Our role", "我们的角色", "Peran kami"), [
    ("We arrange and administer. We are not a clinic or hospital, and we do not diagnose, prescribe, treat or give medical advice.", "我们负责安排与行政事务。我们并非诊所或医院，不作诊断、开药、治疗，也不提供医疗建议。", "Kami mengatur dan mengurus administrasi. Kami bukan klinik atau rumah sakit, dan tidak mendiagnosis, meresepkan, mengobati, atau memberi nasihat medis."),
    ("We do not provide emergency services. In Singapore, call 995.", "我们不提供急救服务。在新加坡请拨打 995。", "Kami tidak menyediakan layanan darurat. Di Singapura, hubungi 995.")])
body += block("disclosure", ("Partners and fees", "合作与费用", "Mitra dan biaya"), [
    ("We may have commercial arrangements with some providers and programme partners, which can include referral fees or partner pricing. Where one applies to an option we put to you, we tell you in writing before you decide.",
     "我们与部分医疗机构及项目合作方可能存在商业安排，包括转介费或合作价格。凡涉及向您提出的方案，我们会在您决定前书面告知。",
     "Kami dapat memiliki kerja sama komersial dengan sebagian penyedia dan mitra program, termasuk biaya rujukan atau harga mitra. Bila berlaku pada pilihan yang kami tawarkan, kami memberitahukannya secara tertulis sebelum Anda memutuskan."),
    ("Our fees and third-party charges are shown separately. You are free to choose any provider.", "我方费用与第三方收费分开列明。您可自由选择任何机构。", "Biaya kami dan biaya pihak ketiga ditampilkan terpisah. Anda bebas memilih penyedia mana pun.")])
body += block("privacy", ("Personal data notice (PDPA)", "个人资料声明（PDPA）", "Pemberitahuan data pribadi (PDPA)"), [
    (f"{LEGAL} collects your name, contact details and inquiry preferences to respond to your inquiry and arrange the services you ask for, in line with Singapore's Personal Data Protection Act 2012.",
     f"{LEGAL} 依照新加坡《2012年个人资料保护法》收集您的姓名、联络方式与咨询偏好，用于回复咨询并安排您所要求的服务。",
     f"{LEGAL} mengumpulkan nama, kontak, dan preferensi Anda untuk menanggapi pertanyaan dan mengatur layanan yang diminta, sesuai Personal Data Protection Act 2012 Singapura."),
    ("Online inquiries are not open yet. The inquiry form on this website does not send or store any information.", "在线咨询尚未开放。本网站的咨询表不会发送或储存任何资料。", "Pertanyaan daring belum dibuka. Formulir di situs ini tidak mengirim atau menyimpan informasi apa pun."),
    ("We share information with providers or travel partners, including those outside Singapore, only as needed for your request and with your consent. We keep it no longer than needed for that purpose or as the law requires.",
     "仅在处理您的请求所需并经您同意时，我们才会向医疗机构或行程合作方（包括新加坡境外者）提供资料。资料保存期限以该用途所需或法律要求为限。",
     "Kami membagikan informasi kepada penyedia atau mitra perjalanan, termasuk di luar Singapura, hanya sesuai kebutuhan permintaan Anda dan dengan persetujuan Anda. Data disimpan sebatas keperluan atau kewajiban hukum."),
    ("Contact details for our Data Protection Officer, for access, correction or withdrawal of consent, will be published here before inquiries open.", "资料保护官的联络方式（用于查阅、更正资料或撤回同意）将在开放咨询前公布于此。", "Kontak Data Protection Officer kami, untuk akses, koreksi, atau penarikan persetujuan, akan dicantumkan di sini sebelum pertanyaan dibuka.")])
page("about", "About & Governance | I Medical Partners", "Our role boundary, partner and fee disclosure, and personal data notice.", body + cta())

# ---------- Inquiry ----------
def field(name, label, options):
    o = '<option value="" data-en="Please select" data-zh="请选择" data-id="Silakan pilih">Please select</option>'
    o += "".join(f'<option value="{html.escape(e)}" data-en="{html.escape(e)}" data-zh="{z}" data-id="{i}">{html.escape(e)}</option>' for e, z, i in options)
    return f'<label>{T(*label)}<select name="{name}" required>{o}</select><small class="err"></small></label>'

form = '<form id="inquiry" novalidate>'
form += f'<div class="warn" role="note"><b>{T("Do not include medical records.", "请勿提供病历资料。", "Jangan sertakan rekam medis.")}</b> {T("Please do not upload, paste or describe diagnoses, test results or other sensitive medical information here.", "请勿在此上传、粘贴或描述诊断、检验结果或其他敏感医疗信息。", "Mohon jangan unggah, tempel, atau uraikan diagnosis, hasil tes, atau informasi medis sensitif lainnya.")}</div>'
form += f'<label>{T("Your name", "您的姓名", "Nama Anda")}<input name="name" required autocomplete="name" maxlength="80"><small class="err"></small></label>'
form += field("language", ("Preferred language", "首选语言", "Bahasa pilihan"), [("English", "英语", "Inggris"), ("Mandarin Chinese", "华语", "Mandarin"), ("Bahasa Indonesia", "印尼语", "Bahasa Indonesia")])
form += field("track", ("Inquiry type", "咨询类别", "Jenis pertanyaan"), [("Specialist care", "专科就诊", "Perawatan spesialis"), ("Health screening", "健康筛查", "Pemeriksaan kesehatan"), ("Wellness and longevity programme", "健康与长寿养护计划", "Program kesehatan dan longevity"), ("Corporate or family retainer", "企业或家庭常年服务", "Retainer korporat atau keluarga")])
form += field("category", ("Specialty or programme category", "专科或项目类别", "Kategori spesialisasi atau program"), [("Not sure yet", "尚未确定", "Belum yakin"), ("Heart and vascular", "心脏与血管", "Jantung dan pembuluh darah"), ("Cancer care", "肿瘤诊疗", "Perawatan kanker"), ("Bone, joint and spine", "骨骼、关节与脊柱", "Tulang, sendi, tulang belakang"), ("Brain and nerves", "脑与神经", "Otak dan saraf"), ("Digestive health", "消化系统", "Pencernaan"), ("Women's and children's health", "妇儿健康", "Kesehatan wanita dan anak"), ("Preventive or biomarker", "预防或生物标志物", "Preventif atau biomarker"), ("Sleep and recovery", "睡眠与恢复", "Tidur dan pemulihan"), ("Nutrition and lifestyle", "营养与生活方式", "Nutrisi dan gaya hidup")])
form += field("timeline", ("Target timeline", "期望时间", "Target waktu"), [("Within 2 weeks", "两周内", "Dalam 2 minggu"), ("Within 1 month", "一个月内", "Dalam 1 bulan"), ("1 to 3 months", "一至三个月", "1–3 bulan"), ("Flexible", "时间弹性", "Fleksibel")])
form += field("travel", ("Travel or visa arrangements needed", "是否需要行程或签证安排", "Perlu pengaturan perjalanan atau visa"), [("No", "不需要", "Tidak"), ("Travel only", "仅行程", "Hanya perjalanan"), ("Visa and travel", "签证与行程", "Visa dan perjalanan")])
form += field("channel", ("Preferred contact channel", "首选联络方式", "Saluran kontak pilihan"), [("WhatsApp", "WhatsApp", "WhatsApp"), ("Phone", "电话", "Telepon"), ("Email", "电邮", "Email")])
form += f'<label>{T("Phone, WhatsApp number or email", "电话、WhatsApp 号码或电邮", "Nomor telepon, WhatsApp, atau email")}<input name="contact" required maxlength="120"><small class="err"></small></label>'
form += f'<label class="check"><input type="checkbox" name="consent" required><span>{T(f"I consent to {LEGAL} collecting, using and disclosing the details above to respond to my inquiry, as described in the <a href=\"about.html#privacy\">personal data notice</a>.", f"我同意 {LEGAL} 按<a href=\"about.html#privacy\">个人资料声明</a>收集、使用及披露以上资料，以回复我的咨询。", f"Saya menyetujui {LEGAL} mengumpulkan, menggunakan, dan mengungkapkan data di atas untuk menanggapi pertanyaan saya, sesuai <a href=\"about.html#privacy\">pemberitahuan data pribadi</a>.")}</span><small class="err"></small></label>'
form += f'<button class="btn gold" type="submit">{T("Submit inquiry", "提交咨询", "Kirim pertanyaan")}</button>'
form += f'<p id="sent" class="warn" role="status" hidden>{T("Online inquiries are not open yet. Nothing has been sent.", "在线咨询尚未开放，资料未发送。", "Pertanyaan daring belum dibuka. Tidak ada yang dikirim.")}</p></form>'

body = hero(("Confidential inquiry", "保密咨询", "Pertanyaan rahasia"), ("Tell us what you need arranged", "告诉我们您需要安排什么", "Sampaikan apa yang perlu kami atur"),
            ("This form is for arranging services only. It is not for medical advice or emergencies. In an emergency in Singapore, call 995.",
             "本表仅用于安排服务，不适用于医疗咨询或紧急情况。在新加坡遇紧急情况请拨打 995。",
             "Formulir ini hanya untuk pengaturan layanan, bukan untuk nasihat medis atau keadaan darurat. Untuk darurat di Singapura, hubungi 995."))
body += section(form, "narrow")
page("inquiry", "Confidential Inquiry | I Medical Partners", "Make a confidential, non-diagnostic inquiry. No medical records needed.", body)

page("404", "Page not found | I Medical Partners", "Page not found.",
     hero(("404", "404", "404"), ("That page is not here", "找不到该页面", "Halaman tidak ditemukan"), ("Please return to the home page.", "请返回首页。", "Silakan kembali ke beranda.")) + section(f'<p class="actions"><a class="btn gold" href="index.html">{T("Home", "首页", "Beranda")}</a></p>'))
# the 404 page is served at any depth, so its links must be root-relative
f404 = OUT / "404.html"
s = f404.read_text(encoding="utf-8")
for a in ('href="assets/', 'src="assets/', 'href="index', 'href="services', 'href="how-it', 'href="specialties', 'href="about', 'href="inquiry'):
    s = s.replace(a, a.replace('="', '="/'))
f404.write_text(s, encoding="utf-8")
print("built", len(list(OUT.glob("*.html"))), "pages")
