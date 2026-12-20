import os
RM="https://i-p.rmcdn.net/6a0d9d06ce0708e8e3f1535f/6575097/image-"
IMAGE_SIZES = {
    "fd40f07d-d514-4564-96ef-3e6e5147a081": (1200, 1800),
    "af813c7c-8a53-405b-adca-fb18916e331a": (1199, 1800),
    "f0e74edd-c5cb-4f5e-a948-7fa57355eba2": (1199, 1800),
    "e6511c6b-dc60-46d2-afc6-4fc5d9ba919a": (1235, 1800),
    "9ead86dd-0674-46bb-aee6-f09967a29648": (1318, 1800),
    "9e8a16cc-ce9c-43c6-a202-711ff6521016": (1318, 1800),
    "debf92dd-c2a9-449d-a2ab-eaa96700cbf0": (1318, 1800),
    "f89651f1-f13a-4f50-85cc-40731142827e": (1200, 1800),
    "170f2a0b-9997-4a82-8920-52524293fb1b": (1800, 1200),
    "894a5e2b-74ef-483e-a43a-bb6098e9bc63": (1200, 1800),
    "9c9e22d1-0622-42d0-9262-5312c741af8c": (1440, 1800),
    "c91a9143-8c97-4898-ba1a-c6920077161c": (1350, 1800),
    "9ba0e765-dd3b-4830-b1e3-ef68434ada56": (1350, 1800),
    "00af2d86-e56b-4438-88f5-5e56f92978c0": (1350, 1800),
    "11a41f34-3884-4c08-88f4-3608eb3b6922": (1350, 1800),
    "d2e66b2a-ed5d-43c8-b3e5-21a4bb07a2df": (1350, 1800),
    "faf0df32-81cb-413b-9a99-d6c61aa8141f": (1351, 1800),
    "20b9690b-688a-4551-a30c-5324d8c4a663": (1200, 1600),
    "72ec35e2-8338-4b20-9729-5f97ce63de72": (1200, 1600),
    "7967680c-1c00-4fcf-88d9-1a17aa4be75d": (1440, 1800),
    "a2a716d5-f4bf-4a55-9601-c223708ba5e2": (1440, 1800),
    "9dfa61db-1b23-48db-932a-655b728d749b": (1440, 1800),
}

def imgs(ids, alt):
    images = []
    for image_id in ids:
        width, height = IMAGE_SIZES[image_id]
        images.append(f'<img src="{RM}{image_id}.jpg" width="{width}" height="{height}" loading="lazy" decoding="async" alt="{alt}">')
    return "".join(images)
def proj(name,when,credits,ids,alt,cls="grid3"):
    cr="".join(f'<span class="mono dim" style="display:block">{c}</span>' for c in credits)
    return f'''<div class="hp"><div class="hph"><h3 class="wide">{name}</h3><span class="mono">{when}</span></div><div class="{cls}">{imgs(ids,alt)}</div><div class="hpc">{cr}</div></div>'''
mot=[("Control","Cruisers United · Music video","https://www.youtube-nocookie.com/embed/AUDh93JOi2E"),
     ("Carry On","Cruisers United · Music video","https://www.youtube-nocookie.com/embed/CVTAU0sRCbM"),
     ("Take Off","Cruisers United · Music video","https://www.youtube-nocookie.com/embed/poEuqPrEAxk"),
     ("Pelczar NYC","Fashion film","https://player.vimeo.com/video/318628169")]
motion="".join(f'<div class="hp"><div class="hph"><h3 class="wide">{n}</h3><span class="mono">{w}</span></div><div class="embed"><iframe src="{u}" title="{n}, Heidi Pelczar motion portfolio" loading="lazy" allow="fullscreen; picture-in-picture" allowfullscreen></iframe></div><div class="hpc"><span class="mono dim">Creative direction · Heidi Pelczar</span></div></div>' for n,w,u in mot)
body=f'''<style>.hp{{display:grid;gap:.875rem;padding:clamp(1.25rem,2.6vw,2rem) 0;border-top:1px solid var(--rule)}}.hph{{display:flex;justify-content:space-between;align-items:baseline;gap:1rem;flex-wrap:wrap}}.hph h3{{margin:0;font-size:clamp(1.75rem,3.6vw,3.5rem)}}.hph .mono{{color:var(--ash)}}.motion{{display:grid;grid-template-columns:1fr 1fr;gap:0 clamp(1rem,3vw,2.5rem)}}@media(max-width:760px){{.motion{{grid-template-columns:1fr}}}}</style>
<section class="head">
  <div class="kick mono dim"><span>Productions · Collaborator</span><span>New York · Available worldwide</span></div>
  <h1 class="wide fit">Heidi Pelczar</h1>
  <p class="lede">Stylist · Creative director. Fashion, objects and the worlds around them.</p>
</section>
<section class="sec">
  <div class="split">
    <figure class="frame" style="max-width:28rem"><img src="{RM}046c7ea7-f3f7-4ea6-a926-7c5da8ca24ce.jpg" width="1067" height="1600" alt="Heidi Pelczar, portrait"></figure>
    <div class="body">
      <p class="big">Heidi Pelczar is a New York-based stylist working across fashion, still life and motion.</p>
      <p>Her practice spans editorial and campaign imagery, bringing a considered eye for silhouette, texture and composition to people and objects alike.</p>
      <p class="soft">Selected work includes Khaite, Aritzia TnAction, Dona and UpWest, with creative direction and styling for UpWest.</p>
      <a class="btn" href="mailto:agent@sanssecret.agency?subject=Heidi%20Pelczar%20booking">Book Heidi ↗</a>
      <p style="display:flex;gap:1.5rem;flex-wrap:wrap"><a class="go" href="https://www.instagram.com/heidikinspelczarnyc/" target="_blank" rel="noopener">Instagram ↗</a><a class="go" href="https://www.heidipelczar.com" target="_blank" rel="noopener">Website ↗</a></p>
    </div>
  </div>
</section>
<section class="sec">
  <div class="rh mono"><span>01 · Still life</span><span>01 / 03</span></div>
  {proj("Khaite","Spring 2024",["Still-life styling · Heidi Pelczar","Photography · Robert Lindholm"],["c91a9143-8c97-4898-ba1a-c6920077161c","9c9e22d1-0622-42d0-9262-5312c741af8c","9ba0e765-dd3b-4830-b1e3-ef68434ada56"],"Heidi Pelczar, Khaite, still-life styling")}
  {proj("Dona","2024",["Styling · Heidi Pelczar","Photography · Will Crakes"],["f0e74edd-c5cb-4f5e-a948-7fa57355eba2","fd40f07d-d514-4564-96ef-3e6e5147a081","af813c7c-8a53-405b-adca-fb18916e331a"],"Heidi Pelczar, Dona, styling")}
  {proj("Objects &amp; compositions","Selected still life",["Still-life styling · Heidi Pelczar","Pelczar NYC photography · Dean Chen","Kate Spade object photography · Morgan Latzko"],["7967680c-1c00-4fcf-88d9-1a17aa4be75d","72ec35e2-8338-4b20-9729-5f97ce63de72","20b9690b-688a-4551-a30c-5324d8c4a663","a2a716d5-f4bf-4a55-9601-c223708ba5e2","9dfa61db-1b23-48db-932a-655b728d749b","e6511c6b-dc60-46d2-afc6-4fc5d9ba919a"],"Heidi Pelczar, Objects and compositions, still-life styling")}
</section>
<section class="sec">
  <div class="rh mono"><span>02 · Fashion</span><span>02 / 03</span></div>
  {proj("Khaite","Holiday editorial · Fall 2023",["Styling · Heidi Pelczar","Photography · Robert Lindholm"],["d2e66b2a-ed5d-43c8-b3e5-21a4bb07a2df","00af2d86-e56b-4438-88f5-5e56f92978c0","11a41f34-3884-4c08-88f4-3608eb3b6922","faf0df32-81cb-413b-9a99-d6c61aa8141f"],"Heidi Pelczar, Khaite, styling","grid4")}
  {proj("Aritzia TnAction","2022",["Styling · Heidi Pelczar","Photography · Siggy Bodolai"],["9ead86dd-0674-46bb-aee6-f09967a29648","9e8a16cc-ce9c-43c6-a202-711ff6521016","debf92dd-c2a9-449d-a2ab-eaa96700cbf0"],"Heidi Pelczar, Aritzia TnAction, styling")}
  {proj("UpWest","Summer 2023",["Creative direction &amp; styling · Heidi Pelczar","Photography · Jace Lumley"],["f89651f1-f13a-4f50-85cc-40731142827e","170f2a0b-9997-4a82-8920-52524293fb1b","894a5e2b-74ef-483e-a43a-bb6098e9bc63"],"Heidi Pelczar, UpWest, creative direction and styling")}
</section>
<section class="sec">
  <div class="rh mono"><span>03 · Motion</span><span>03 / 03</span></div>
  <div class="motion">{motion}</div>
  <p style="margin-top:1rem"><a class="go" href="https://www.heidipelczar.com/motion" target="_blank" rel="noopener">View full motion portfolio ↗</a></p>
</section>
<section class="sec tail">
  <div class="board"><div class="sticks" aria-hidden="true"></div><h2 class="wide slt">Work with Heidi.</h2><p class="lede">Bookings and enquiries through Sans Secret.</p></div>
  <p style="margin-top:1.5rem;display:flex;flex-wrap:wrap;gap:1.5rem;align-items:center"><a class="btn" href="mailto:agent@sanssecret.agency?subject=Heidi%20Pelczar%20booking">agent@sanssecret.agency ↗</a><a class="go" href="productions.html">All productions ↗</a></p>
</section>'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"pages","heidi-pelczar.html"),"w",encoding="utf-8").write(body)
print("ok")
