#!/usr/bin/env python3
"""Writes tools/pages/open-call.html: the open call in English, Spanish, French and Arabic.
Copy is the live open call (Open Call 002), set in the Self-Titled frame. Run before tools/build.py."""
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RM = "https://i-p.rmcdn.net/6a0d9d06ce0708e8e3f1535f/6575097/image-"
DIG = ["0b6216a2-5fb6-40dd-a3b7-d1ce83ab6e21", "fd31148b-1d6e-4fd2-ac47-de6aaef910e1",
       "19da1011-99a6-41e7-bfc4-76105478c666", "37bd62c3-12d1-4abe-b933-177929fa0d10"]
APPLY = "https://app.flowboardpro.com/scout/sans-secret"

T = {
 "en": dict(dir="ltr", h1="Open call", kick="Open call 002 · Always open",
  hook="Every card on our board has two sides. Applying starts with the back.",
  lede="We scout year round. Send four digitals and your details. No experience and no professional photos are needed. If there is a fit, we will contact you directly.",
  inperson_k="In person · Morocco · Winter 2026",
  inperson="We are scouting in Casablanca, Agadir, Ifrane and Marrakech. Apply below and we may meet you in person.",
  look_h="What we look for", look="Structure, movement, presence, and the discipline to develop. Not styling. Not followers.",
  dig_h="Your digitals", dig="Four photos, taken recently, in natural light against a plain wall.",
  steps=["Headshot, facing camera", "Profile, side on", "Full length, facing camera", "Three quarter or upper body"],
  caps=["Head", "Profile", "Full", "Three quarter"], example="Example digitals · Camille, Sans Secret",
  dig_note="No makeup. Hair natural and away from the face. Fitted clothing: a tank and jeans, or a simple form-fitting outfit. No filters, no editing. We are evaluating structure and presence, not styling.",
  det_h="Your details", det="Name, age, current city, height, measurements, shoe size, Instagram, and whether you are currently represented.",
  apply="Apply", via="Applications are handled through FlowboardPro, our scouting platform.",
  before_h="Before you submit", before1="Are you consistent. Are you coachable. Are you ready to work.",
  before2="Development is long-term work. If you are looking for overnight results, we are not the right fit.",
  not_h="What this is not", not_="This is not a promise of representation. It is an introduction. We are not signing in volume.",
  after_h="After you submit", after="We review every submission and reply when there is a fit, usually within 30 days. If you have not heard from us, you are welcome to apply again in six months with new digitals.",
  req_k="Requirements", req="Applicants must be 16 or older, or apply with written consent from a parent or guardian. Applicants under 18 must include a parent or guardian's contact details.",
  safe_k="Safety", safe="Sans Secret will never ask you to pay to be considered or represented. We only contact applicants from an @sanssecret.agency email address or @sans.secret on Instagram.",
  scam="How to spot a modeling scam",
  priv_k="Privacy", priv="By submitting, you allow Sans Secret to review your materials for representation. We do not share or sell your information.",
  tal_k="Talent", tal_h="A point of view. A career to build.",
  tal1="We consider actors, recording artists, hosts, dancers and creators for representation.",
  tal2="You do not need to fit every category. You need a point of view, something to develop, and the readiness to help build it.",
  tal3='Apply by email to <a href="mailto:agent@sanssecret.agency?subject=Talent%20%2F%20">agent@sanssecret.agency</a>, subject line "Talent / Your Name". Include:',
  cats=[("Actors", "Current headshot, resume, reel or self-tape, location and work eligibility"),
        ("Recording artists", "Two or three tracks (streaming links only), performance video, short bio, social links"),
        ("Hosts, creators, reality TV", "Social links, a short reel, and the entertainment work you want to build beyond the feed")],
  ask="And answer, briefly:",
  qs=["What are you building?", "Why does representation make sense for you now?", "What should the next 12 months change?", "What makes your work distinct?", "Are you currently represented? Where, and for what?"],
  close="No movement without meaning.", guide="(Guide in English)"),
 "es": dict(dir="ltr", h1="Convocatoria abierta", kick="Convocatoria 002 · Siempre abierta",
  hook="Cada tarjeta de nuestro board tiene dos caras. La solicitud empieza por el reverso.",
  lede="Buscamos talento todo el año. Envía cuatro digitales y tus datos. No necesitas experiencia ni fotos profesionales. Si encajas, te contactaremos directamente.",
  inperson_k="En persona · Marruecos · Invierno 2026",
  inperson="Buscamos nuevos perfiles en Casablanca, Agadir, Ifrane y Marrakech. Presenta tu solicitud abajo y podremos conocerte en persona.",
  look_h="Qué buscamos", look="Estructura, movimiento, presencia y la disciplina para crecer. No el estilismo. No los seguidores.",
  dig_h="Tus digitales", dig="Cuatro fotos recientes, con luz natural y sobre una pared lisa.",
  steps=["Primer plano, de frente", "Perfil, de lado", "Cuerpo entero, de frente", "Tres cuartos o medio cuerpo"],
  caps=["Cara", "Perfil", "Cuerpo entero", "Tres cuartos"], example="Digitales de ejemplo · Camille, Sans Secret",
  dig_note="Sin maquillaje. Pelo natural y despejado de la cara. Ropa ajustada: camiseta de tirantes y vaqueros, o un conjunto sencillo y ceñido. Sin filtros ni retoques. Evaluamos estructura y presencia, no estilismo.",
  det_h="Tus datos", det="Nombre, edad, ciudad actual, altura, medidas, talla de calzado, Instagram y si tienes representación actualmente.",
  apply="Enviar solicitud", via="Las solicitudes se gestionan a través de FlowboardPro, nuestra plataforma de scouting.",
  before_h="Antes de enviar", before1="¿Eres constante? ¿Aceptas dirección? ¿Estás listo para trabajar?",
  before2="El desarrollo es un trabajo a largo plazo. Si buscas resultados de la noche a la mañana, no somos la agencia adecuada.",
  not_h="Lo que esto no es", not_="Esto no es una promesa de representación. Es una presentación. No firmamos en volumen.",
  after_h="Después de enviar", after="Revisamos cada solicitud y respondemos cuando hay encaje, normalmente en un plazo de 30 días. Si no tienes noticias nuestras, puedes volver a presentarte dentro de seis meses con digitales nuevos.",
  req_k="Requisitos", req="Debes tener 16 años o más, o presentarte con el consentimiento por escrito de tu padre, madre o tutor legal. Los menores de 18 años deben incluir los datos de contacto de su padre, madre o tutor legal.",
  safe_k="Seguridad", safe="Sans Secret nunca te pedirá dinero para ser considerado ni representado. Solo contactamos a los candidatos desde una dirección @sanssecret.agency o desde @sans.secret en Instagram.",
  scam="Cómo detectar una estafa de modelaje",
  priv_k="Privacidad", priv="Al enviar tu solicitud, autorizas a Sans Secret a revisar tus materiales con fines de representación. No compartimos ni vendemos tu información.",
  tal_k="Talento", tal_h="Una mirada propia. Una carrera por construir.",
  tal1="Consideramos actores, artistas musicales, presentadores, bailarines y creadores para representación.",
  tal2="No necesitas encajar en todas las categorías. Necesitas un punto de vista, algo que desarrollar y la disposición para construirlo juntos.",
  tal3='Envía tu solicitud por email a <a href="mailto:agent@sanssecret.agency?subject=Talent%20%2F%20">agent@sanssecret.agency</a> con el asunto "Talent / Tu nombre". Incluye:',
  cats=[("Actores", "Headshot actual, currículum, reel o self-tape, ubicación y permiso de trabajo"),
        ("Artistas musicales", "Dos o tres temas (solo enlaces de streaming), vídeo en directo, biografía breve y redes sociales"),
        ("Presentadores, creadores, reality", "Redes sociales, un reel breve y el trabajo de entretenimiento que quieres construir más allá del feed")],
  ask="Y responde brevemente:",
  qs=["¿Qué estás construyendo?", "¿Por qué tiene sentido el management para ti ahora?", "¿Qué deberían cambiar los próximos 12 meses?", "¿Qué hace que tu trabajo sea distinto?", "¿Tienes representación actualmente? ¿Dónde y para qué?"],
  close="Ningún movimiento sin intención.", guide="(Guía en inglés)"),
 "fr": dict(dir="ltr", h1="Casting ouvert", kick="Casting ouvert 002 · Toute l'année",
  hook="Chaque carte de notre board a deux faces. Votre candidature commence par le verso.",
  lede="Nous repérons toute l'année. Envoyez quatre digitals et vos informations. Aucune expérience ni photo professionnelle n'est nécessaire. Si votre profil correspond, nous vous contacterons directement.",
  inperson_k="En personne · Maroc · Hiver 2026",
  inperson="Nous recherchons de nouveaux profils à Casablanca, Agadir, Ifrane et Marrakech. Postulez ci-dessous : nous pourrons vous rencontrer en personne.",
  look_h="Ce que nous recherchons", look="La structure, le mouvement, la présence et la discipline pour évoluer. Pas le stylisme. Pas les abonnés.",
  dig_h="Vos digitals", dig="Quatre photos récentes, en lumière naturelle, devant un mur uni.",
  steps=["Portrait, face caméra", "Profil, de côté", "En pied, face caméra", "Trois-quarts ou buste"],
  caps=["Visage", "Profil", "En pied", "Trois-quarts"], example="Exemple de digitals · Camille, Sans Secret",
  dig_note="Sans maquillage. Cheveux naturels, dégagés du visage. Tenue ajustée : un débardeur et un jean, ou une tenue simple et près du corps. Sans filtre, sans retouche. Nous évaluons la structure et la présence, pas le stylisme.",
  det_h="Vos informations", det="Nom, âge, ville actuelle, taille, mensurations, pointure, Instagram, et si vous êtes actuellement représenté(e).",
  apply="Postuler", via="Les candidatures sont gérées via FlowboardPro, notre plateforme de scouting.",
  before_h="Avant de postuler", before1="Êtes-vous constant(e) ? Savez-vous recevoir des conseils ? Êtes-vous prêt(e) à travailler ?",
  before2="Le développement est un travail de long terme. Si vous cherchez des résultats immédiats, nous ne sommes pas la bonne agence.",
  not_h="Ce que ce n'est pas", not_="Ce n'est pas une promesse de représentation. C'est une introduction. Nous ne signons pas en volume.",
  after_h="Après votre candidature", after="Nous examinons chaque candidature et répondons lorsque votre profil correspond, généralement sous 30 jours. Sans nouvelles de notre part, vous pouvez postuler à nouveau dans six mois avec de nouveaux digitals.",
  req_k="Conditions", req="Les candidat(e)s doivent avoir 16 ans ou plus, ou postuler avec l'accord écrit d'un parent ou tuteur légal. Les moins de 18 ans doivent indiquer les coordonnées d'un parent ou tuteur légal.",
  safe_k="Sécurité", safe="Sans Secret ne vous demandera jamais de payer pour être considéré(e) ou représenté(e). Nous contactons les candidat(e)s uniquement depuis une adresse @sanssecret.agency ou depuis @sans.secret sur Instagram.",
  scam="Repérer une arnaque au mannequinat",
  priv_k="Confidentialité", priv="En postulant, vous autorisez Sans Secret à examiner vos documents en vue d'une représentation. Nous ne partageons ni ne vendons vos informations.",
  tal_k="Talents", tal_h="Un point de vue. Une carrière à construire.",
  tal1="Nous étudions les candidatures des acteurs, artistes musicaux, présentateurs, danseurs et créateurs.",
  tal2="Vous n'avez pas besoin de correspondre à toutes les catégories. Il vous faut un point de vue, quelque chose à développer, et l'envie de le construire avec nous.",
  tal3='Postulez par e-mail à <a href="mailto:agent@sanssecret.agency?subject=Talent%20%2F%20">agent@sanssecret.agency</a>, objet « Talent / Votre nom ». Joignez :',
  cats=[("Comédiens", "Headshot récent, CV, bande démo ou self-tape, ville et autorisation de travail"),
        ("Artistes musicaux", "Deux ou trois titres (liens de streaming uniquement), vidéo live, courte biographie, réseaux sociaux"),
        ("Animateurs, créateurs, télé-réalité", "Réseaux sociaux, une courte bande démo et le projet de divertissement que vous voulez construire au-delà du feed")],
  ask="Et répondez brièvement :",
  qs=["Que construisez-vous ?", "Pourquoi le management a-t-il du sens pour vous maintenant ?", "Que devraient changer les 12 prochains mois ?", "Qu'est-ce qui rend votre travail singulier ?", "Êtes-vous actuellement représenté(e) ? Où, et pour quoi ?"],
  close="Aucun mouvement sans intention.", guide="(Guide en anglais)"),
 "ar": dict(dir="rtl", h1="دعوة مفتوحة", kick="استقبال الطلبات طوال العام",
  hook="لكل بطاقة في لوحتنا وجهان. ويبدأ طلبك بالوجه الخلفي.",
  lede="نبحث عن وجوه جديدة طوال العام. أرسل أربع صور طبيعية حديثة ومعلوماتك. لا تحتاج إلى خبرة أو صور احترافية. سنتواصل معك مباشرة إذا كان ملفك مناسباً.",
  inperson_k="لقاءات مباشرة · المغرب · شتاء 2026",
  inperson="نبحث عن وجوه جديدة في الدار البيضاء وأكادير وإفران ومراكش. قدّم طلبك أدناه، وقد نلتقي بك شخصياً.",
  look_h="ما نبحث عنه", look="الملامح والحركة والحضور والانضباط للتطور. لا نعتمد على التنسيق أو عدد المتابعين.",
  dig_h="صورك الطبيعية", dig="أربع صور حديثة في ضوء طبيعي أمام خلفية بسيطة.",
  steps=["صورة للوجه من الأمام", "صورة جانبية", "صورة كاملة من الأمام", "صورة لثلاثة أرباع الجسم أو للنصف العلوي"],
  caps=["الوجه", "الجانب", "الجسم كاملاً", "ثلاثة أرباع"], example="صور توضيحية · Camille، Sans Secret",
  dig_note="من دون مكياج أو فلاتر أو تعديل. شعر طبيعي بعيد عن الوجه وملابس بسيطة تُظهر هيئة الجسم. نقيّم الملامح والحضور، لا التنسيق.",
  det_h="معلوماتك", det="الاسم والعمر ومدينة الإقامة والطول والمقاسات ومقاس الحذاء وحساب إنستغرام، وما إذا كنت ممثلاً لدى وكالة حالياً.",
  apply="إرسال الطلب", via="تُستقبل الطلبات عبر FlowboardPro، منصتنا لاكتشاف المواهب.",
  before_h="قبل التقديم", before1="هل تلتزم باستمرار؟ هل تتقبل التوجيه؟ هل أنت مستعد للعمل؟",
  before2="التطوير عمل طويل المدى. إذا كنت تبحث عن نتائج فورية، فقد لا نكون الوكالة المناسبة لك.",
  not_h="ما لا تعنيه هذه الدعوة", not_="التقديم ليس وعداً بالتمثيل. إنه بداية تعارف. نختار من نمثلهم بعناية.",
  after_h="بعد التقديم", after="نراجع كل طلب ونتواصل عندما يكون الملف مناسباً، عادة خلال 30 يوماً. إذا لم تتلق رداً، يمكنك التقديم مجدداً بعد ستة أشهر بصور طبيعية جديدة.",
  req_k="الشروط", req="يجب أن يكون عمرك 16 عاماً أو أكثر، أو أن تقدم بموافقة خطية من ولي أمرك. على من هم دون 18 عاماً إرفاق بيانات التواصل مع ولي الأمر.",
  safe_k="الأمان", safe="لن تطلب Sans Secret منك دفع المال للنظر في طلبك أو لتمثيلك. نتواصل فقط من بريد ينتهي بـ @sanssecret.agency أو حساب @sans.secret على إنستغرام.",
  scam="كيف تتعرف إلى الاحتيال في مجال عرض الأزياء",
  priv_k="الخصوصية", priv="بتقديم طلبك، تسمح لـ Sans Secret بمراجعة موادك للنظر في تمثيلك. لا نشارك معلوماتك ولا نبيعها.",
  tal_k="المواهب", tal_h="رؤية خاصة. ومسار مهني نبنيه معاً.",
  tal1="ننظر في طلبات التمثيل من الممثلين والفنانين الموسيقيين ومقدمي البرامج والراقصين وصنّاع المحتوى.",
  tal2="لا تحتاج إلى الانتماء إلى كل الفئات. تحتاج إلى رؤية خاصة، وعمل قابل للتطوير، ورغبة في بنائه معنا.",
  tal3='قدّم عبر البريد <a href="mailto:agent@sanssecret.agency?subject=Talent%20%2F%20">agent@sanssecret.agency</a> بعنوان «Talent / اسمك». أرفق:',
  cats=[("التمثيل", "صورة شخصية حديثة، سيرة مهنية، شريط مشاهد أو اختبار مصور، مدينة الإقامة وتصريح العمل"),
        ("الموسيقى", "مقطعين أو ثلاثة عبر روابط استماع، فيديو أداء حي، نبذة قصيرة وحسابات التواصل"),
        ("التقديم وصناعة المحتوى وتلفزيون الواقع", "حسابات التواصل وشريط قصير وفكرة المشروع الترفيهي الذي ترغب في تطويره")],
  ask="وأجب بإيجاز:",
  qs=["ما الذي تعمل على بنائه؟", "لماذا تناسبك إدارة المواهب الآن؟", "ما الذي تريد تغييره خلال الاثني عشر شهراً المقبلة؟", "ما الذي يميز عملك؟", "هل لديك تمثيل حالياً؟ أين وفي أي مجال؟"],
  close="لا خطوة بلا قصد.", guide="(دليل بالإنجليزية)"),
}

def block(code, c):
    e = lambda s: html.escape(s, quote=False)
    hidden = "" if code == "en" else " hidden"
    # Match the card-back order in the brand kit: head, three-quarter, profile, full length.
    order = (0, 3, 1, 2)
    steps = "".join(
        f'<li><span class="mono">0{position}</span><span>{e(c["steps"][i])}</span></li>'
        for position, i in enumerate(order, 1)
    )
    digs = "".join(
        f'<figure class="frame"><img src="{RM}{DIG[i]}.jpg" width="1365" height="2048" '
        f'loading="lazy" decoding="async" alt="{e(c["caps"][i])}">'
        f'<figcaption class="mono"><span>0{position}</span><span>{e(c["caps"][i])}</span></figcaption></figure>'
        for position, i in enumerate(order, 1)
    )
    cats = "".join(f'<li><span class="mono">0{i+1}</span><span><b>{e(a)}</b>{e(b)}</span></li>' for i, (a, b) in enumerate(c["cats"]))
    qs = "".join(f'<li><span class="mono">0{i+1}</span><span>{e(q)}</span></li>' for i, q in enumerate(c["qs"]))
    return f'''<div class="lang" lang="{code}" dir="{c["dir"]}" data-lang="{code}"{hidden}>
<section class="head">
  <div class="kick mono dim"><span>{e(c["kick"])}</span><span class="langs-slot"></span></div>
  <h1 class="wide">{e(c["h1"])}</h1>
  <p class="lede">{e(c["hook"])}</p>
  <p class="lede soft" style="margin-top:1rem">{e(c["lede"])}</p>
  <p style="margin-top:2rem"><a class="btn" href="{APPLY}" target="_blank" rel="noopener">{e(c["apply"])} ↗</a></p>
</section>
<section class="sec">
  <div class="rh mono"><span>{e(c["inperson_k"])}</span><span>01 / 04</span></div>
  <div class="split"><h2 class="wide">{e(c["look_h"])}</h2><div class="body"><p class="big">{e(c["look"])}</p><p>{e(c["inperson"])}</p></div></div>
</section>
<section class="sec">
  <div class="rh mono"><span>{e(c["dig_h"])}</span><span>02 / 04</span></div>
  <div class="split"><h2 class="wide">{e(c["dig_h"])}</h2><div class="body"><p class="big">{e(c["dig"])}</p><ol class="steps">{steps}</ol><p class="soft">{e(c["dig_note"])}</p></div></div>
  <div class="back" style="margin-top:clamp(1.75rem,4vw,3rem)"><div class="bh"><img src="assets/wordmark-ink.png" width="1200" height="136" alt="Sans Secret"><span class="mono">{e(c["dig_h"])}</span></div><div class="grid4">{digs}</div><div class="foot mono"><span>{e(c["example"])}</span></div></div>
</section>
<section class="sec">
  <div class="rh mono"><span>{e(c["det_h"])}</span><span>03 / 04</span></div>
  <div class="split"><h2 class="wide">{e(c["det_h"])}</h2><div class="body"><p class="big">{e(c["det"])}</p><a class="btn" href="{APPLY}" target="_blank" rel="noopener">{e(c["apply"])} ↗</a><p class="mono dim">{e(c["via"])}</p></div></div>
  <div class="credits" style="margin-top:clamp(2rem,4vw,3rem)">
    <div><span class="mono">{e(c["before_h"])}</span><b>{e(c["before1"])}</b><span class="soft">{e(c["before2"])}</span></div>
    <div><span class="mono">{e(c["not_h"])}</span><b>{e(c["not_"])}</b></div>
    <div><span class="mono">{e(c["after_h"])}</span><span>{e(c["after"])}</span></div>
  </div>
  <div class="credits" style="margin-top:1.5rem">
    <div><span class="mono">{e(c["safe_k"])}</span><span>{e(c["safe"])}</span><a class="go" href="mother-agency.html">{e(c["scam"])} {"" if code=="en" else e(c["guide"])} ↗</a></div>
    <div><span class="mono">{e(c["req_k"])}</span><span class="soft">{e(c["req"])}</span></div>
    <div><span class="mono">{e(c["priv_k"])}</span><span class="soft">{e(c["priv"])}</span></div>
  </div>
</section>
<section class="sec">
  <div class="rh mono"><span>{e(c["tal_k"])}</span><span>04 / 04</span></div>
  <div class="split"><h2 class="wide">{e(c["tal_h"])}</h2><div class="body"><p class="big">{e(c["tal1"])}</p><p>{e(c["tal2"])}</p><p>{c["tal3"]}</p><ol class="steps">{cats}</ol><p>{e(c["ask"])}</p><ol class="steps">{qs}</ol></div></div>
  <p class="pull" style="margin-top:clamp(2.5rem,6vw,5rem)">{e(c["close"])}</p>
</section>
</div>'''

LANG_NAMES = {"en": "English", "es": "Español", "fr": "Français", "ar": "العربية"}
langs_ui = '<div class="langs" role="group" aria-label="Language">' + "".join(
    f'<button type="button" data-l="{k}" lang="{k}" aria-label="{LANG_NAMES[k]}" '
    f'aria-pressed="{str(k=="en").lower()}">{k.upper()}</button>' for k in T
) + '</div>'
script = """<script>
(() => {
  const template = document.getElementById("langs-ui");
  const panels = new Map(Array.from(document.querySelectorAll(".lang"), panel => [panel.dataset.lang, panel]));
  const labels = { en: "Language", es: "Idioma", fr: "Langue", ar: "اللغة" };
  panels.forEach((panel, lang) => {
    const slot = panel.querySelector(".langs-slot");
    slot.appendChild(template.content.cloneNode(true));
    slot.querySelector(".langs").setAttribute("aria-label", labels[lang]);
  });

  function selectLanguage(lang, moveFocus = false) {
    if (!panels.has(lang)) lang = "en";
    const selected = panels.get(lang);
    panels.forEach((panel, key) => {
      panel.hidden = key !== lang;
      panel.querySelectorAll(".langs button").forEach(button => {
        button.setAttribute("aria-pressed", String(button.dataset.l === lang));
      });
    });
    document.documentElement.lang = lang;
    document.documentElement.dir = selected.dir;
    document.title = "Sans Secret · " + selected.querySelector("h1").textContent;
    if (moveFocus) selected.querySelector('[data-l="' + lang + '"]').focus({ preventScroll: true });
    try { localStorage.setItem("ss-lang", lang); } catch (_) {}
  }

  document.addEventListener("click", event => {
    const button = event.target.closest(".langs button");
    if (button) selectLanguage(button.dataset.l, true);
  });
  let saved = "";
  try { saved = localStorage.getItem("ss-lang"); } catch (_) {}
  const preferred = (navigator.language || "en").slice(0, 2).toLowerCase();
  selectLanguage(panels.has(saved) ? saved : panels.has(preferred) ? preferred : "en");
})();
</script>"""
out = f'<template id="langs-ui">{langs_ui}</template>\n' + "\n".join(block(k, v) for k, v in T.items()) + "\n" + script
open(os.path.join(ROOT, "tools", "pages", "open-call.html"), "w", encoding="utf-8").write(out)
print("wrote tools/pages/open-call.html")
