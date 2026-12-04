"""The two expedition pages. Copy carried over from the previous site."""
from common import *

SPITI = {
    "file": "expedition-spiti-2027.html",
    "title": "Ghost of the Himalayas", "sub": "In search of the snow leopard, in winter Spiti",
    "hero": "hero-pugmark", "hero_alt": "Snow leopard pugmarks in fresh snow",
    "eyebrow": "Kiang Expedition · 22–31 January 2027",
    "dates_short": "22–31 Jan 2027 · 6 guests",
    "facts": [("Location", "Spiti Valley, Himachal Pradesh"), ("Altitude", "4,150 m"), ("Duration", "10 days · 9 nights"),
              ("Dates", "22–31 Jan 2027"), ("Group", "6 guests")],
    "feature": {"video": "spiti-leopard", "poster": "spiti-leopard-poster", "kicker": "From the field", "h": "The ghost, seen",
                "p": ["Some winters, the mountains keep their secret. Other times, a snow leopard settles on a far ridge and watches you back.",
                      "There is no guarantee of a sighting. What we offer is time in the right place, in the cold and the quiet of Spiti, with people who know it well."],
                "caption": "Filmed on a Kiang expedition in Spiti, 2025."},
    "days": [
        ("Day 01", "Fri · 22 Jan", "Chandigarh to Rampur", "We pick you up from Chandigarh airport and begin the journey into the Himalaya. A 7–8 hour drive through the Sutlej valley brings you to Rampur for the night."),
        ("Day 02", "Sat · 23 Jan", "Rampur to Kaza (or Tabo)", "An 8–9 hour drive takes you deeper into Spiti as the altitude climbs to 3,800 m. Kaza is your acclimatisation base: take it easy and drink plenty of water. In bad weather, we halt at Tabo."),
        ("Day 03", "Sun · 24 Jan", "Kaza to Chicham", "A 1.5-hour drive over the Chicham Bridge, one of Asia's highest motorable suspension bridges, to Chicham village at 4,150 m, your base for the expedition. An easy afternoon walk to get to know the landscape."),
        ("Day 04", "Mon · 25 Jan", "Chicham — acclimatisation", "A slow day. Gentle walks around Chicham, tuning your eyes and body to the terrain while the altitude settles."),
        ("Day 05", "Tue · 26 Jan", "Snow leopard tracking", "An early start with our naturalist, scanning cliffs and slopes for fresh pugmarks, scrapes and the cat itself."),
        ("Day 06", "Wed · 27 Jan", "Snow leopard tracking", "A full day in the field, covering the valley's best wildlife corridors on foot and by vehicle."),
        ("Day 07", "Thu · 28 Jan", "Snow leopard tracking", "Tracking continues across high ridges and frozen valleys."),
        ("Day 08", "Fri · 29 Jan", "Snow leopard tracking", "The final tracking day."),
        ("Day 09", "Sat · 30 Jan", "Chicham to Rampur", "We leave Chicham and make the long drive back to Rampur."),
        ("Day 10", "Sun · 31 Jan", "Rampur to Chandigarh", "The drive back to Chandigarh, where the expedition ends."),
    ],
    "wild_intro": "The valleys and ridges around Chicham are among the richest snow leopard habitats in the world. On drives and walks, we look for:",
    "wild": [("Mammals", ["Snow leopard", "Asiatic ibex", "Blue sheep (bharal)", "Red fox", "Himalayan wolf"]),
             ("Birds", ["Golden eagle", "Lammergeier (bearded vulture)", "Red-billed chough", "Alpine chough", "Himalayan snowcock"])],
    "place_h": "Spiti and Chicham",
    "place": ["Spiti Valley, in the cold desert of Himachal Pradesh, is one of the last true wildernesses in India. Chicham sits at 4,150 m across one of Asia's highest motorable bridges, in the heart of snow leopard country.",
              "Frozen streams, old gorges and snow-dusted peaks. In January the valley is silent, cold and extraordinary."],
    "place_meta": [("Altitude", "4,150 m"), ("Location", "Chicham, Himachal Pradesh"), ("Best season", "December to February")],
    "before": [
        ("Extreme cold", "Temperatures routinely drop to −25 °C and can fall to −30 °C at night. Layered clothing is essential. A detailed packing list follows with your booking confirmation."),
        ("Limited bathing", "Daily showers are not recommended in this cold. Water pipes can freeze, affecting water supply. We will always do our best to keep you comfortable."),
        ("Altitude", "Chicham is at 4,150 m. Mountain sickness is a real risk, which is why we build in two acclimatisation days. Hypothermia is possible if precautions are ignored. Listen to your guides, drink water and move slowly."),
        ("Mountain weather", "Roads can close without warning. Snowfall, landslides and black ice are all possible, and the itinerary may shift. Patience is part of the trip."),
        ("Book flexible return tickets", "Please avoid a non-refundable return ticket from Chandigarh. Book a flexible or refundable flight, as road closures are common, and keep a buffer day at the end of your trip."),
        ("Dry toilets", "In some homestays and remote stops, dry composting toilets are the only option. They are clean and well kept. Bring your own toilet paper and a small headlamp."),
    ],
    "pack": [("Clothing and general", ["Trekking shoes <em>(with ankle support)</em>", "30 L daypack with rain cover", "2 pairs of thermals", "1 woollen sweater", "2 fleece layers", "1 padded jacket", "4 quick-dry T-shirts", "Dry-fit trekking pants", "Sunglasses and sun hat", "Gloves, balaclava and woollen cap", "2 pairs of woollen socks", "Trekking pole <em>(optional)</em>", "Rain jacket and pants, or poncho", "Sunscreen (SPF 50) and moisturiser", "Light towel and lip balm", "Toilet paper <em>(avoid wet wipes)</em>", "Toiletries", "Reusable bags <em>(for used clothes)</em>", "Two water bottles", "Personal medical kit"]),
             ("Camera gear (optional)", ["High-resolution camera body", "Telephoto lens, 400 mm or longer", "Teleconverter <em>(recommended)</em>", "At least three charged batteries", "Sturdy tripod"])],
    "docs": ["A soft copy of a government photo ID (driving licence, Aadhaar or passport) is needed for local permits. Carry the original throughout the trip.",
             "We send a disclaimer form before the expedition. Print it, read it, sign it and hand it to your expedition leader at the first briefing."],
    "incl": [("Accommodation", "Day 1 to Day 9, twin sharing. Three meals a day, with tea, coffee and snacks."),
             ("Transport", "All local transport, Chandigarh to Chandigarh."),
             ("Naturalist", "An expert naturalist to help find snow leopards and other wildlife."),
             ("Equipment", "Spotting scopes and binoculars, shared."),
             ("Permits", "All Inner Line Permits (Indian and foreign nationals), photography fees and community welfare fees."),
             ("Safety", "A high-altitude medical kit and oxygen cylinder, carried throughout.")],
    "excl": ["Flights", "Travel insurance", "Personal porter <em>(on request)</em>", "Personal expenses", "Anything not listed under inclusions"],
    "pdf": "spiti-snow-leopard-2027.pdf",
    "closed": False,
}

RAJ = {
    "file": "expedition-rajasthan-2026.html",
    "title": "The Land of Bustards", "sub": "A winter birding tour across the wetlands, grasslands and desert of Rajasthan",
    "hero": "landscape-rajasthan-hero", "hero_alt": "Vultures gathered at a desert waterhole in Rajasthan",
    "eyebrow": "Kiang Expedition · 8–16 December 2026 · Closed",
    "facts": [("Location", "Rajasthan, India"), ("Habitat", "Wetland · grassland · desert"), ("Duration", "9 days · 8 nights"),
              ("Dates", "8–16 Dec 2026"), ("Group", "6 guests")],
    "feature": {"image": "rajasthan-bustard", "kicker": "From the field", "h": "Three habitats, one circuit",
                "p": ["The route moves from the flooded jheels of Bharatpur, through the open grassland of Tal Chhapar, to the dunes of the Thar: three of India's most distinct bird habitats in one journey.",
                      "At its centre is the Great Indian Bustard, one of the world's most critically endangered birds, with fewer than two hundred left, almost all of them in this corner of the desert."],
                "caption": "A Great Indian Bustard in Desert National Park."},
    "days": [
        ("Day 01", "Tue · 8 Dec", "Arrive Delhi", "We meet you at Delhi airport and transfer you to your hotel. Rest, then a welcome dinner and briefing in the evening."),
        ("Day 02", "Wed · 9 Dec", "Delhi to Bharatpur", "A four-hour drive south to Bharatpur for lunch, then a rickshaw safari in Keoladeo National Park, a UNESCO World Heritage Site and one of the great wintering grounds on the Central Asian flyway."),
        ("Day 03", "Thu · 10 Dec", "Bharatpur to Tal Chhapar", "A dawn session in Keoladeo, then about seven hours northwest into Shekhawati, reaching Tal Chhapar by dinner."),
        ("Day 04", "Fri · 11 Dec", "A day at Tal Chhapar", "Dawn in the grassland for raptors and the Indian Spotted Creeper. In the evening, the harrier roost: Montagu's, Pallid and Marsh Harriers coming in by the dozen."),
        ("Day 05", "Sat · 12 Dec", "Tal Chhapar to Bikaner", "A last dawn at Tal Chhapar, then three hours west to Bikaner. The afternoon at Jorbeer, with its winter gathering of Steppe Eagles, vultures and Yellow-eyed Pigeons."),
        ("Day 06", "Sun · 13 Dec", "Bikaner to Khichan", "A dawn return to Jorbeer, then three hours to Khichan. In the late afternoon, Demoiselle Cranes come to drink at Khichan Lake."),
        ("Day 07", "Mon · 14 Dec", "Khichan to Jaisalmer", "Before sunrise at the Chugga Ghar, where 15,000 to 20,000 Demoiselle Cranes come to feed on grain laid out by villagers. Then three hours to Jaisalmer."),
        ("Day 08", "Tue · 15 Dec", "Desert National Park", "A pre-dawn start into Desert National Park with permits and local trackers, looking for the Great Indian Bustard, MacQueen's Bustard, Stoliczka's Bushchat, sandgrouse and desert larks."),
        ("Day 09", "Wed · 16 Dec", "Jaisalmer to Delhi", "A final morning at Gadisar Lake, then the afternoon flight from Jaisalmer to Delhi, where the tour ends."),
    ],
    "wild_intro": "Over two hundred species are possible across the route. These are the ones that anchor each stop.",
    "wild": [("Wetland · Bharatpur", ["Sarus Crane", "Painted Stork", "Black-necked Stork", "Bar-headed Goose", "Greater Spotted Eagle"]),
             ("Grassland · Tal Chhapar", ["Indian Spotted Creeper", "Montagu's Harrier", "Eastern Imperial Eagle", "White-browed Bushchat", "Cream-coloured Courser"]),
             ("Desert · Khichan, Jorbeer, DNP", ["Great Indian Bustard", "MacQueen's Bustard", "Demoiselle Crane", "Yellow-eyed Pigeon", "Stoliczka's Bushchat"]),
             ("Mammals", ["Blackbuck", "Chinkara", "Desert fox", "Indian desert jird", "Nilgai"])],
    "place_h": "Rajasthan in winter",
    "place": ["In December, Rajasthan's wetlands, grasslands and desert fill with wintering birds. Waterfowl arrive in Keoladeo down the Central Asian flyway, harriers and eagles hunt over Tal Chhapar, and in the Thar the Demoiselle Cranes gather in thousands.",
              "It is a circuit of long drives and early starts, with a great deal of variety in nine days."],
    "place_meta": [("Habitat", "Wetland, grassland, desert"), ("Location", "Rajasthan, India"), ("Best season", "November to February")],
    "before": [
        ("Long drives", "This is a circuit, not a single base. Several days involve three to seven hours on the road."),
        ("Cold dawns, warm afternoons", "Mornings and evenings can be cold, especially on open jeeps, while afternoons are mild. Layer up."),
        ("Dawn and dusk", "The best birding is in first and last light: pre-dawn starts, a long midday break, and evenings in the field."),
        ("Permits and trackers", "Desert National Park needs permits in advance and local trackers on radio. We handle this, but sightings of rare species are never guaranteed."),
        ("A domestic flight", "The tour ends with a flight from Jaisalmer to Delhi. Carry a government photo ID throughout."),
    ],
    "pack": [("Clothing and footwear", ["Quick-dry shirts <em>(earth tones)</em>", "Trekking or cargo pants", "1 fleece layer", "1 light down jacket", "Thermal top <em>(and bottom, optional)</em>", "Socks and innerwear", "Sun cap and woollen cap", "Buff or neck gaiter", "Light gloves", "Walking shoes", "Sandals for the rooms"]),
             ("Birding gear", ["Binoculars", "Camera and telephoto lens", "Batteries, charger and memory cards", "Tripod or monopod", "Field guide or birding app <em>(optional)</em>", "Notebook and pen"])],
    "docs": ["A soft copy of a government photo ID is needed for park permits and the flight. Carry the original throughout.",
             "We send a disclaimer form before the trip. Sign it and hand it to your expedition leader at the first briefing."],
    "incl": [("Accommodation", "All 8 nights, twin sharing, with three meals a day."),
             ("Transport", "All road transfers, Delhi to Delhi, including the Jaisalmer–Delhi flight."),
             ("Naturalist", "An expert birding naturalist throughout."),
             ("Permits and fees", "Park entry, safari, photography and Desert National Park tracker fees."),
             ("Equipment", "A shared spotting scope."),
             ("Safety", "A medical kit carried throughout.")],
    "excl": ["Flights to and from Delhi", "Travel insurance", "Personal expenses <em>(laundry, drinks, tips)</em>", "Anything not listed under inclusions"],
    "pdf": "rajasthan-birding-2026.pdf",
    "closed": True,
}


def page(t, price):
    facts = "".join(f'<div><div class="label">{l}</div><div class="value">{v}</div></div>' for l, v in t["facts"])
    facts += f'<div><div class="label">Price</div><div class="value">{price}</div></div>'
    f = t["feature"]
    if "video" in f:
        media = f"""<div class="feature-media tall"><video autoplay muted loop playsinline preload="metadata" poster="images/{f['poster']}.jpg" aria-label="A snow leopard filmed in Spiti">
          <source src="images/m/{f['video']}.webm" type="video/webm" media="(max-width: 700px)"><source src="images/m/{f['video']}.mp4" type="video/mp4" media="(max-width: 700px)"><source src="images/{f['video']}.webm" type="video/webm"><source src="images/{f['video']}.mp4" type="video/mp4"></video></div>"""
    else:
        media = f'<div class="feature-media wide">{pic(f["image"], "A Great Indian Bustard in Desert National Park")}</div>'
    days = "".join(f'<div class="day"><div class="meta">{d}<span>{dt}</span></div><div><h3>{h}</h3><p>{p}</p></div></div>' for d, dt, h, p in t["days"])
    cls = "cols four" if len(t["wild"]) == 4 else "cols"
    wild = "".join(f'<div><div class="list-label">{l}</div><ul class="plain-list">{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for l, xs in t["wild"])
    place = "".join(f"<p>{p}</p>" for p in t["place"])
    pmeta = "".join(f'<div><div class="t">{l}</div><div class="d">{v}</div></div>' for l, v in t["place_meta"])
    before = "".join(f"<div><div><h3>{h}</h3><p>{p}</p></div></div>" for h, p in t["before"])
    pack = "".join(f'<div><div class="list-label">{l}</div><ul class="plain-list">{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for l, xs in t["pack"])
    docs = "".join(f"<p>{p}</p>" for p in t["docs"])
    incl = "".join(f'<div><div class="t">{l}</div><div class="d">{v}</div></div>' for l, v in t["incl"])
    excl = "".join(f"<li>{x}</li>" for x in t["excl"])
    notice = ""
    if t["closed"]:
        notice = '<div class="notice"><p><span class="badge closed">Closed</span>&nbsp; This departure is not running. Write to us to hear about future dates.</p><a class="link" href="contact.html#expeditions">Get in touch →</a></div>'
    contact_line = ("Interested in a future departure? Write to us." if t["closed"]
                    else "Ask us anything about the trip, or reserve a place.")

    return f"""
<section class="hero short">
  {pic(t['hero'], t['hero_alt'], "hero-media", lazy=False)}
  <div class="hero-shade"></div>
  <div class="hero-content"><div class="eyebrow">{t['eyebrow']}</div><h1>{t['title']}</h1><p class="hero-sub">{t['sub']}</p></div>
</section>
<div class="wrap">
  <div class="facts">{facts}</div>
  {notice}
  <a class="back" href="expeditions.html">← All expeditions</a>

  <section class="section reveal">
    <div class="feature">{media}
      <div><span class="eyebrow">{f['kicker']}</span><h2 style="margin:14px 0 24px">{f['h']}</h2>
        <div class="prose">{"".join(f"<p>{p}</p>" for p in f['p'])}</div><p class="caption">{f['caption']}</p></div>
    </div>
  </section>

  <section class="section reveal" aria-labelledby="it-h">
    <div class="section-head"><div><span class="eyebrow">Day by day</span><h2 id="it-h">Itinerary</h2></div></div>
    <div class="days">{days}</div>
  </section>

  <section class="section reveal" aria-labelledby="wl-h">
    <div class="section-head"><div><span class="eyebrow">What we look for</span><h2 id="wl-h">Wildlife</h2></div></div>
    <p class="lead" style="margin:0 0 40px">{t['wild_intro']}</p>
    <div class="{cls}">{wild}</div>
  </section>

  <section class="section reveal" aria-labelledby="pl-h">
    <div class="split">
      <div><span class="eyebrow">The place</span><h2 id="pl-h" style="margin-top:14px">{t['place_h']}</h2></div>
      <div><div class="prose">{place}</div><div class="terms" style="margin-top:32px">{pmeta}</div></div>
    </div>
  </section>

  <section class="section reveal" aria-labelledby="bf-h">
    <div class="section-head"><div><span class="eyebrow">Read this carefully</span><h2 id="bf-h">Before you go</h2></div></div>
    <div class="numbered">{before}</div>
  </section>

  <section class="section reveal" aria-labelledby="pk-h">
    <div class="section-head"><div><span class="eyebrow">What to bring</span><h2 id="pk-h">Packing list</h2></div></div>
    <div class="cols">{pack}</div>
    <div style="margin-top:48px; max-width:720px"><div class="list-label">Documents</div><div class="prose">{docs}</div></div>
  </section>

  <section class="section reveal" aria-labelledby="in-h">
    <div class="section-head"><div><span class="eyebrow">The terms</span><h2 id="in-h">What's included</h2></div></div>
    <div class="terms">{incl}</div>
    <div class="cols" style="margin-top:56px; max-width:920px">
      <div><div class="list-label">Not included</div><ul class="plain-list">{excl}</ul></div>
      <div><div class="list-label">Payment and cancellation</div>
        <p style="color:var(--text-2);margin:0 0 16px">A non-refundable advance of 25% confirms your booking. The balance is due at least 20 days before departure.</p>
        <div class="cancel"><span>Cancelling 11–20 days before departure</span><span>50%</span></div>
        <div class="cancel"><span>Cancelling 10 days or fewer before</span><span>100%</span></div>
      </div>
    </div>
  </section>
</div>
<section class="trip-contact reveal">
  <div class="display">Questions?</div>
  <p>{contact_line} We reply within two working days.</p>
  <div class="footer-actions">
    <a class="btn solid" href="contact.html#expeditions">Enquire about this trip</a>
    <a class="btn" href="{t['pdf']}" download>Download the brochure (PDF)</a>
  </div>
</section>
{"" if t.get("closed") else f'<div class="trip-bar"><div><span>{price}</span><small>{t["dates_short"] if "dates_short" in t else ""}</small></div><a class="btn solid" href="contact.html#expeditions">Enquire</a></div>'}
"""


def build(write, spiti_price, spiti_inr=""):
    sp = spiti_price()
    sp_val = sp + (" pp" if SPITI_USD else "") + (f'<small class="price-inr">{spiti_inr} pp</small>' if spiti_inr else "")
    for t, price, desc in [
        (SPITI, sp_val, "Ten days in winter Spiti looking for the snow leopard, 22–31 January 2027. Six guests, led by Kiang Collective from Chicham at 4,150 m."),
        (RAJ, f"US$ {RAJASTHAN_USD:,} pp", "A nine-day winter birding tour across Rajasthan's wetlands, grasslands and desert, in search of the Great Indian Bustard. This departure is closed."),
    ]:
        ld = {"@context": "https://schema.org", "@type": "TouristTrip", "name": t["title"], "description": desc,
              "url": f"{SITE}/{t['file']}", "image": f"{SITE}/images/{t['hero']}.jpg",
              "provider": {"@type": "Organization", "name": "Kiang Collective", "url": SITE}}
        write(t["file"], head(f"{t['title']} — {'Snow Leopard Expedition, Spiti 2027' if t is SPITI else 'Rajasthan Birding Tour 2026'} | Kiang Collective",
                              desc, t["file"], f"images/{t['hero']}.jpg", t["hero_alt"], [ld])
              + nav("expeditions.html") + page(t, price) + footer())
