#!/usr/bin/env python3
"""Generates the Efkay Cab static site. Run: python3 build.py
Edit PHONE / DISPLAY below to change contact numbers everywhere
(also update WA in assets/js/main.js)."""
import urllib.parse

PHONE = "919867588748"
DISPLAY = "+91 98675 88748"
EMAIL = "Efkaycab@gmail.com"
SITE = "Efkay Cab"


def wa(msg="Hi Efkay Cab, I would like to book a cab."):
    return f"https://wa.me/{PHONE}?text=" + urllib.parse.quote(msg)


WA_SVG = '<svg class="wa-ic" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'


def I(n, cls=""):
    return f'<i data-lucide="{n}" class="{cls}" aria-hidden="true"></i>'


def ph(label, icon="image", cls="", style=""):
    return f'<div class="ph {cls}" style="{style}" role="img" aria-label="Image placeholder: {label}"><span>{I(icon)}{label}</span></div>'


NAV = [
    ("index.html", "Home"),
    ("car-rental.html", "Car Rental"),
    ("mumbai-sightseeing.html", "Mumbai Sightseeing"),
    ("airport-transfer.html", "Airport Transfer"),
    ("outstation.html", "Outstation"),
    ("fleet.html", "Fleet"),
    ("contact.html", "Contact"),
]

LOGO_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/></svg>'


def logo(foot=False):
    return f'<a href="index.html" class="logo" aria-label="{SITE} home"><span class="lm">{LOGO_SVG}</span><span>Efkay Cab<small>Mumbai car &amp; taxi service</small></span></a>'


def shell(file, title, desc, body, active):
    links = "".join(
        f'<a class="l{" on" if f == active else ""}" href="{f}">{n}</a>' for f, n in NAV
    )
    fav = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%231457e5'/%3E%3Cpath d='M7 19h18v-4l-3-4H10l-3 4z' fill='white'/%3E%3C/svg%3E"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#1457e5">
<link rel="icon" href="{fav}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<div class="topbar"><div class="container">
  <span>{I("clock")} Open 24 hours, 7 days a week</span>
  <div class="tb-r"><a href="tel:+{PHONE}">{I("phone")} {DISPLAY}</a><a href="mailto:{EMAIL}">{I("mail")} {EMAIL}</a></div>
</div></div>
<header class="site"><div class="container nav">
  {logo()}
  <nav class="menu" id="menu" aria-label="Main">{links}</nav>
  <div class="nav-cta">
    <a class="btn btn-primary btn-sm" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} Book on WhatsApp</a>
    <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="menu">{I("menu")}</button>
  </div>
</div></header>
<main>
{body}
</main>
<footer>
<div class="container">
  <div class="cols">
    <div>{logo(True)}<p>Reliable cabs in Mumbai for airport transfers, city sightseeing, car rental and outstation trips. Clean cars, polite drivers, clear fares.</p></div>
    <div><h5>Services</h5><ul>
      <li><a href="car-rental.html">Car rental with driver</a></li>
      <li><a href="mumbai-sightseeing.html">Mumbai sightseeing</a></li>
      <li><a href="airport-transfer.html">Airport pickup &amp; drop</a></li>
      <li><a href="outstation.html">Outstation cabs</a></li></ul></div>
    <div><h5>Company</h5><ul>
      <li><a href="fleet.html">Our fleet</a></li>
      <li><a href="about.html">About us</a></li>
      <li><a href="contact.html">Contact</a></li>
      <li><a href="index.html#faq">FAQs</a></li></ul></div>
    <div class="ct"><h5>Contact</h5><ul>
      <li>{I("phone")}<a href="tel:+{PHONE}">{DISPLAY}</a></li>
      <li>{WA_SVG}<a href="{wa()}" target="_blank" rel="noopener">Chat on WhatsApp</a></li>
      <li>{I("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>{I("map-pin")}<span>Mumbai, Maharashtra, India</span></li></ul></div>
  </div>
  <div class="copy"><span>&copy; <span id="yr">2026</span> Efkay Cab. All rights reserved.</span><span>Fares and availability are confirmed at the time of booking.</span></div>
</div>
</footer>
<a class="wa-float" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WA_SVG}<span>Chat on WhatsApp</span></a>
<script src="https://cdn.jsdelivr.net/npm/lucide@0.469.0/dist/umd/lucide.min.js"></script>
<script src="assets/js/main.js"></script>
</body>
</html>
"""


def write(file, title, desc, body, active=None):
    with open(file, "w", encoding="utf-8") as f:
        f.write(shell(file, title, desc, body, active or file))
    print("wrote", file)


def phero(title, desc, crumb, extra=""):
    return f"""<section class="phero"><div class="container">
<div class="crumb"><a href="index.html">Home</a>{I("chevron-right")}<span>{crumb}</span></div>
<h1>{title}</h1><p>{desc}</p>
<div class="acts"><a class="btn btn-white" href="{wa('Hi Efkay Cab, I want to book: ' + crumb)}" target="_blank" rel="noopener">{WA_SVG} Book on WhatsApp</a><a class="btn btn-line-w" href="tel:+{PHONE}">{I("phone")} Call {DISPLAY}</a></div>
</div></section>"""


def cta(title="Ready to book your ride?", text="Send us your pickup, drop and time on WhatsApp. We reply with a confirmed fare and driver details."):
    return f"""<section class="cta-sec"><div class="container"><div class="cta-box">
<div><h2>{title}</h2><p>{text}</p></div>
<div class="acts"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} Chat on WhatsApp</a>
<a class="btn btn-line-w" href="tel:+{PHONE}">{I("phone-call")} Call {DISPLAY}</a></div>
</div></div></section>"""


def faq(items, title="Questions people ask us", sub="Can't find your answer? Message us and we will reply quickly."):
    d = "".join(f"<details><summary>{q}{I('chevron-down')}</summary><p>{a}</p></details>" for q, a in items)
    return f"""<section id="faq"><div class="container faq-grid">
<div><span class="tag">{I("circle-help")} FAQ</span><h2>{title}</h2><p class="lead" style="margin:14px 0 24px">{sub}</p>
<a class="btn btn-ghost" href="{wa('Hi Efkay Cab, I have a question.')}" target="_blank" rel="noopener">{WA_SVG} Ask on WhatsApp</a></div>
<div>{d}</div></div></section>"""


VEHICLES = [
    ("Hatchback", "Swift, WagonR or similar", "car-front", [("users", "4 seats"), ("luggage", "2 bags")]),
    ("Sedan", "Dzire, Etios or similar", "car", [("users", "4 seats"), ("luggage", "3 bags")]),
    ("Ertiga / SUV", "Maruti Ertiga or similar", "car-front", [("users", "6 seats"), ("luggage", "3 bags")]),
    ("Innova Crysta", "Toyota Innova or similar", "car", [("users", "7 seats"), ("luggage", "4 bags")]),
]


def car_cards(n=4):
    out = ""
    for name, eg, ic, feats in VEHICLES[:n]:
        li = "".join(f"<li>{I(i)}{t}</li>" for i, t in feats) + f"<li>{I('snowflake')}AC</li>"
        out += f"""<article class="car">{ph(name + ' photo', ic)}<h4>{name}</h4><p class="eg">{eg}</p><ul>{li}</ul>
<a class="btn btn-ghost btn-sm" href="{wa('Hi Efkay Cab, I want to book a ' + name)}" target="_blank" rel="noopener">Book this car</a></article>"""
    return out


# ---------------------------------------------------------------- HOME
home = f"""
<section class="hero"><div class="container grid">
  <div>
    <span class="tag">{I("map-pin")} Serving all of Mumbai &amp; MMR</span>
    <h1>Mumbai's cab service you can <em>count on</em>, day or night.</h1>
    <p class="lead">Airport pickups, city sightseeing, car rental with driver and outstation trips. Clean cars, trained drivers and fares you know before you ride.</p>
    <div class="cta">
      <a class="btn btn-primary" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} Book on WhatsApp</a>
      <a class="btn btn-ghost" href="tel:+{PHONE}">{I("phone")} {DISPLAY}</a>
    </div>
    <div class="mini">
      <div>{I("shield-check")}Verified drivers</div>
      <div>{I("clock")}On-time pickups</div>
      <div>{I("indian-rupee")}Clear fares</div>
    </div>
  </div>
  <div class="hero-art">
    {ph("Hero photo: cab on Marine Drive", "image")}
    <div class="chip c1"><span class="bub">{I("plane-landing")}</span><div>Airport pickup<small>Driver tracks your flight</small></div></div>
    <div class="chip c2"><div><span class="stars">{I("star")}{I("star")}{I("star")}{I("star")}{I("star")}</span><small>Loved by riders</small></div></div>
  </div>
</div></section>

<div class="container book-wrap">
<div class="book" data-book>
  <div class="tabs" role="tablist" aria-label="Choose a service">
    <button type="button" class="on" role="tab" aria-selected="true" data-type="Airport transfer">{I("plane")} Airport transfer</button>
    <button type="button" role="tab" aria-selected="false" data-type="Car rental">{I("car")} Car rental</button>
    <button type="button" role="tab" aria-selected="false" data-type="Mumbai sightseeing">{I("landmark")} Sightseeing</button>
    <button type="button" role="tab" aria-selected="false" data-type="Outstation">{I("route")} Outstation</button>
  </div>
  <form>
    <div class="fld" data-f="pick"><label for="b-pick">Pickup location</label><input id="b-pick" name="pick" placeholder="Area, hotel or terminal" required></div>
    <div class="fld" data-f="drop"><label for="b-drop">Drop location</label><input id="b-drop" name="drop" placeholder="Where to?"></div>
    <div class="fld"><label for="b-date">Date</label><input id="b-date" type="date" name="date" required></div>
    <div class="fld"><label for="b-time">Time</label><input id="b-time" type="time" name="time" required></div>
    <div class="fld"><label for="b-car">Vehicle</label><select id="b-car" name="car"><option>Hatchback</option><option selected>Sedan</option><option>Ertiga / SUV</option><option>Innova Crysta</option><option>Tempo Traveller</option></select></div>
    <button class="btn btn-primary" type="submit">{WA_SVG} Get fare</button>
  </form>
</div>
</div>

<section class="trust"><div class="container"><div class="row">
  <div class="it">{I("headphones")}<div><h4>24/7 support</h4><p>Real people on call and WhatsApp.</p></div></div>
  <div class="it">{I("badge-check")}<div><h4>Fixed fares</h4><p>No meter surprises or surge pricing.</p></div></div>
  <div class="it">{I("sparkles")}<div><h4>Clean AC cars</h4><p>Sanitised and checked before every trip.</p></div></div>
  <div class="it">{I("user-check")}<div><h4>Polite chauffeurs</h4><p>Police verified, local route experts.</p></div></div>
</div></div></section>

<section class="services" id="services"><div class="container">
  <div class="sec-head"><span class="tag">{I("layout-grid")} What we do</span><h2>Four ways we get you there</h2>
  <p class="lead">Pick the service that fits your day. Each one comes with a professional driver, fuel and a clear quote.</p></div>
  <div class="bento">
    <a class="tile t1" href="airport-transfer.html"><div><div class="ib">{I("plane")}</div><h3>Airport pickup &amp; drop</h3><p>Meet-and-greet at Chhatrapati Shivaji Maharaj International Airport, with flight tracking so a late landing never leaves you stranded.</p></div><span class="go">Explore airport transfers {I("arrow-right")}</span><div class="deco">{I("plane")}</div></a>
    <a class="tile t2" href="car-rental.html"><div><div class="ib">{I("key-round")}</div><h3>Car rental with driver</h3><p>Hire a car by the hour or day for meetings, shopping, weddings or errands.</p></div><span class="go" style="color:var(--blue)">See rental packages {I("arrow-right")}</span></a>
    <a class="tile t3" href="mumbai-sightseeing.html"><div><div class="ib">{I("landmark")}</div><h3>Mumbai sightseeing</h3><p>Gateway of India, Marine Drive, Haji Ali and more, with a driver who knows the city.</p></div><span class="go">Plan a city tour {I("arrow-right")}</span><div class="deco">{I("landmark")}</div></a>
    <a class="tile t4" href="outstation.html"><div><div class="ib">{I("route")}</div><h3>Outstation cabs</h3><p>One-way and round trips to Pune, Lonavala, Nashik, Alibaug, Shirdi, Goa and beyond. Comfortable seats for long drives.</p></div><span class="go" style="color:var(--blue)">View popular routes {I("arrow-right")}</span><div class="deco">{I("mountain")}</div></a>
  </div>
</div></section>

<section class="sight" id="sightseeing"><div class="container">
  <div class="head"><div style="max-width:620px"><span class="tag on-dark">{I("camera")} Mumbai sightseeing</span><h2>See the city's best, without the parking and the haggling.</h2></div>
  <a class="btn btn-white" href="mumbai-sightseeing.html">View tour packages {I("arrow-right")}</a></div>
  <div class="stops">
    <article class="stop">{ph("Gateway of India", "landmark", "dark")}<div class="b"><h4>Gateway of India</h4><p>Mumbai's famous waterfront arch, next to the Taj Mahal Palace hotel.</p><div class="meta">{I("clock")} 45 min stop</div></div></article>
    <article class="stop">{ph("Marine Drive", "waves", "dark")}<div class="b"><h4>Marine Drive</h4><p>The curved sea-facing boulevard, best at sunset.</p><div class="meta">{I("clock")} 30 min stop</div></div></article>
    <article class="stop">{ph("Haji Ali Dargah", "building-2", "dark")}<div class="b"><h4>Haji Ali Dargah</h4><p>A mosque and tomb on an islet, reached by a causeway at low tide.</p><div class="meta">{I("clock")} 45 min stop</div></div></article>
    <article class="stop">{ph("Bandra-Worli Sea Link", "sunset", "dark")}<div class="b"><h4>Bandra-Worli Sea Link</h4><p>Drive across the cable-stayed bridge and see Bandra's Bandstand.</p><div class="meta">{I("clock")} 40 min stop</div></div></article>
  </div>
  <div class="pkgs"><span>{I("timer")} Half-day (4 hrs)</span><span>{I("sun")} Full-day (8 hrs)</span><span>{I("moon-star")} Evening city lights</span><span>{I("sparkles")} Custom itinerary</span></div>
</div></section>

<section id="airport"><div class="container split">
  <div class="art-stack">{ph("Driver with name board at arrivals", "plane-landing")}
    <div class="float"><b>{I("radar")} Flight tracking</b><p>We monitor your flight, so your driver is waiting even if you land early or late.</p></div></div>
  <div>
    <span class="tag">{I("plane")} Airport transfers</span>
    <h2>Land in Mumbai. Your driver is already there.</h2>
    <p class="lead" style="margin:16px 0 0">Fixed-fare pickup and drop for both terminals, at any hour. No queues for a taxi and no bargaining.</p>
    <div class="terms"><span>{I("plane-landing")} Terminal 1</span><span>{I("plane-takeoff")} Terminal 2</span><span>{I("moon-star")} Late-night flights</span></div>
    <ul class="checks">
      <li>{I("check")}<div><b>Meet and greet</b><span>Driver waits at arrivals with your name on a board.</span></div></li>
      <li>{I("check")}<div><b>Free waiting time</b><span>Extra time after landing to collect bags and clear immigration.</span></div></li>
      <li>{I("check")}<div><b>Door-to-door drop</b><span>Home, hotel, office or railway station across Mumbai and Navi Mumbai.</span></div></li>
    </ul>
    <a class="btn btn-primary" style="margin-top:24px" href="airport-transfer.html">See airport details {I("arrow-right")}</a>
  </div>
</div></section>

<section class="fleet" id="fleet"><div class="container">
  <div class="sec-head center"><span class="tag">{I("car-front")} Our fleet</span><h2>The right car for every group</h2>
  <p class="lead" style="margin-inline:auto">From a solo business trip to a family holiday, pick the size that fits your people and luggage.</p></div>
  <div class="cars">{car_cards()}</div>
  <p style="text-align:center;margin-top:30px">Travelling with a bigger group? <a href="fleet.html" style="color:var(--blue);font-weight:700">See Tempo Traveller and the full fleet</a></p>
</div></section>

<section id="outstation"><div class="container">
  <div class="sec-head"><span class="tag">{I("route")} Outstation</span><h2>Popular trips from Mumbai</h2>
  <p class="lead">Distances and times are approximate and depend on traffic. Message us for an exact fare for your date.</p></div>
  <div class="route-list">
    <div class="route"><span class="ic-b">{I("building")}</span><div><h4>Mumbai to Pune</h4><p>Via Mumbai-Pune Expressway</p></div><div class="m">{I("gauge")}~150 km</div><div class="m t">{I("timer")}~3 to 4 hrs</div><a class="btn btn-ghost btn-sm" href="{wa('Hi Efkay Cab, I need a cab Mumbai to Pune.')}" target="_blank" rel="noopener">Get fare</a></div>
    <div class="route"><span class="ic-b">{I("trees")}</span><div><h4>Mumbai to Lonavala</h4><p>Hill station weekend trips</p></div><div class="m">{I("gauge")}~85 km</div><div class="m t">{I("timer")}~2 to 3 hrs</div><a class="btn btn-ghost btn-sm" href="{wa('Hi Efkay Cab, I need a cab Mumbai to Lonavala.')}" target="_blank" rel="noopener">Get fare</a></div>
    <div class="route"><span class="ic-b">{I("sailboat")}</span><div><h4>Mumbai to Alibaug</h4><p>Beaches and fort visits</p></div><div class="m">{I("gauge")}~95 km</div><div class="m t">{I("timer")}~2.5 to 3.5 hrs</div><a class="btn btn-ghost btn-sm" href="{wa('Hi Efkay Cab, I need a cab Mumbai to Alibaug.')}" target="_blank" rel="noopener">Get fare</a></div>
    <div class="route"><span class="ic-b">{I("church")}</span><div><h4>Mumbai to Nashik &amp; Shirdi</h4><p>Pilgrimage and vineyard tours</p></div><div class="m">{I("gauge")}~170 to 250 km</div><div class="m t">{I("timer")}~4 to 6 hrs</div><a class="btn btn-ghost btn-sm" href="{wa('Hi Efkay Cab, I need a cab Mumbai to Nashik/Shirdi.')}" target="_blank" rel="noopener">Get fare</a></div>
    <div class="route"><span class="ic-b">{I("tree-palm")}</span><div><h4>Mumbai to Goa</h4><p>Multi-day round trips</p></div><div class="m">{I("gauge")}~590 km</div><div class="m t">{I("timer")}~10 to 12 hrs</div><a class="btn btn-ghost btn-sm" href="{wa('Hi Efkay Cab, I need a cab Mumbai to Goa.')}" target="_blank" rel="noopener">Get fare</a></div>
  </div>
  <div style="margin-top:34px"><a class="btn btn-primary" href="outstation.html">All outstation details {I("arrow-right")}</a></div>
</div></section>

<section class="steps"><div class="container">
  <div class="sec-head center"><span class="tag">{I("list-checks")} How it works</span><h2>Booked in four easy steps</h2></div>
  <div class="step-row">
    <div class="step"><div class="n">{WA_SVG}</div><h4>Message us</h4><p>Share pickup, drop, date and time on WhatsApp or call.</p></div>
    <div class="step"><div class="n">{I("indian-rupee")}</div><h4>Get your fare</h4><p>We quote a clear fare with what is included.</p></div>
    <div class="step"><div class="n">{I("file-check")}</div><h4>Confirm</h4><p>You get car, driver name and number before the trip.</p></div>
    <div class="step"><div class="n">{I("car")}</div><h4>Ride</h4><p>Your driver arrives on time. Sit back and relax.</p></div>
  </div>
</div></section>

<section class="why"><div class="container grid">
  <div><span class="tag on-dark">{I("award")} Why Efkay Cab</span><h2>Small team. Big on being on time.</h2>
  <p class="lead" style="margin:16px 0 28px">We do fewer things and do them properly: a well-kept car, a courteous driver and a fare that does not change on the day.</p>
  <a class="btn btn-white" href="about.html">About us {I("arrow-right")}</a></div>
  <div class="why-list">
    <div>{I("shield-check")}<h4>Safe &amp; verified</h4><p>Background-checked drivers and well-maintained cars.</p></div>
    <div>{I("wallet")}<h4>Honest pricing</h4><p>Fares are agreed upfront. Tolls and parking are stated clearly.</p></div>
    <div>{I("map")}<h4>Local expertise</h4><p>Drivers who know Mumbai's shortcuts and traffic patterns.</p></div>
    <div>{I("headset")}<h4>Always reachable</h4><p>Call or message at any hour, including during your trip.</p></div>
  </div>
</div></section>

<!-- NOTE: sample reviews. Replace with real customer reviews before promoting the site. -->
<section id="reviews"><div class="container">
  <div class="sec-head center"><span class="tag">{I("star")} Rider feedback</span><h2>What riders say</h2></div>
  <div class="rev-grid">
    <div class="rev big"><div class="stars">{I("star")}{I("star")}{I("star")}{I("star")}{I("star")}</div><blockquote>Our flight landed at 2 am and the driver was already at arrivals with a name board. No stress, no haggling.</blockquote><div class="who"><span class="av">R</span><div><b>Rahul S.</b><small>Airport transfer</small></div></div></div>
    <div class="rev"><div class="stars">{I("star")}{I("star")}{I("star")}{I("star")}{I("star")}</div><blockquote>Spent a full day seeing Mumbai with our parents. The driver suggested the right order to avoid crowds.</blockquote><div class="who"><span class="av">P</span><div><b>Priya &amp; family</b><small>Sightseeing</small></div></div></div>
    <div class="rev"><div class="stars">{I("star")}{I("star")}{I("star")}{I("star")}{I("star")}</div><blockquote>Smooth Pune round trip. The car was spotless and the fare matched the quote exactly.</blockquote><div class="who"><span class="av">A</span><div><b>Amit K.</b><small>Outstation</small></div></div></div>
  </div>
</div></section>
"""
home += faq([
    ("How do I book a cab?", "Message us on WhatsApp, call us, or use the booking form on this page. Share your pickup, drop, date and time, and we reply with a fare and driver details."),
    ("Are your fares fixed?", "Yes. We confirm the fare before the trip. Tolls, parking and state taxes are mentioned in the quote, so there are no surprises."),
    ("Do you track flights for airport pickups?", "Yes. Share your flight number and we monitor arrival time, so your driver is there even when the flight is early or delayed."),
    ("Can I hire a car for a whole day in Mumbai?", "Yes. Our car rental packages cover 4, 8 and 12 hours, and you can add extra hours or kilometres as needed."),
    ("Which cars can I choose?", "Hatchback, sedan, Ertiga, Innova Crysta and Tempo Traveller. All are air-conditioned and driven by professional chauffeurs."),
    ("Can I cancel or change my booking?", "Yes. Please tell us as early as you can. Our cancellation terms are shared along with your booking confirmation."),
]) + cta()
write("index.html", "Efkay Cab | Mumbai Cab Service: Airport Transfer, Sightseeing, Car Rental, Outstation",
      "Book reliable cabs in Mumbai. Airport pickup and drop, Mumbai sightseeing, car rental with driver and outstation taxis at clear fares.", home)

# ---------------------------------------------------------------- CAR RENTAL
b = phero("Car rental with driver in Mumbai", "Hire a car and chauffeur by the hour or day. Perfect for business meetings, shopping, weddings and city errands.", "Car Rental")
b += f"""<section><div class="container">
<div class="sec-head center"><span class="tag">{I("timer")} Packages</span><h2>Choose how long you need the car</h2><p class="lead" style="margin-inline:auto">Typical packages are below. Fare depends on the car you pick, so message us for an exact quote.</p></div>
<div class="g3">
<div class="pk"><div class="ib">{I("timer")}</div><h3>4 hours</h3><p>Short errands and meetings</p><div class="big">40 km</div><p>included distance</p>
<ul><li>{I("check")}Professional driver</li><li>{I("check")}Fuel included</li><li>{I("check")}Extra hours on request</li></ul><a class="btn btn-ghost" href="{wa('Hi Efkay Cab, I want the 4 hour / 40 km car rental package.')}" target="_blank" rel="noopener">Get fare</a></div>
<div class="pk hot"><span class="badge">Most booked</span><div class="ib">{I("sun")}</div><h3>8 hours</h3><p>A full working day</p><div class="big">80 km</div><p>included distance</p>
<ul><li>{I("check")}Professional driver</li><li>{I("check")}Fuel included</li><li>{I("check")}Ideal for meetings and shopping</li></ul><a class="btn btn-primary" href="{wa('Hi Efkay Cab, I want the 8 hour / 80 km car rental package.')}" target="_blank" rel="noopener">Get fare</a></div>
<div class="pk"><div class="ib">{I("calendar-days")}</div><h3>12 hours</h3><p>Weddings and long days</p><div class="big">120 km</div><p>included distance</p>
<ul><li>{I("check")}Professional driver</li><li>{I("check")}Fuel included</li><li>{I("check")}Multi-day rates available</li></ul><a class="btn btn-ghost" href="{wa('Hi Efkay Cab, I want the 12 hour / 120 km car rental package.')}" target="_blank" rel="noopener">Get fare</a></div>
</div>
<p class="note">{I("info")} Extra hours and kilometres are charged beyond the package. Toll, parking and interstate tax are extra and shown in your quote.</p>
</div></section>

<section class="band"><div class="container split">
<div><span class="tag">{I("briefcase")} Use cases</span><h2>One car, whatever your day looks like</h2>
<p class="lead" style="margin:16px 0 26px">Keep a car and driver at your disposal so you never wait for a ride or hunt for parking.</p>
<ul class="checks"><li>{I("check")}<div><b>Business &amp; corporate</b><span>Back-to-back meetings across Nariman Point, BKC and Andheri.</span></div></li>
<li>{I("check")}<div><b>Weddings &amp; events</b><span>Smart cars with neatly dressed drivers for guests and family.</span></div></li>
<li>{I("check")}<div><b>Shopping &amp; family days</b><span>Wait between stops without paying for repeated rides.</span></div></li></ul></div>
{ph("Chauffeur opening car door", "car")}
</div></section>

<section><div class="container"><div class="sec-head"><span class="tag">{I("car-front")} Choose a car</span><h2>Available vehicles</h2></div><div class="cars">{car_cards()}</div></div></section>
"""
b += faq([
    ("Is fuel included in the rental?", "Yes, fuel is included within the package kilometres."),
    ("What if I need the car for longer?", "Tell your driver or message us. Extra hours and kilometres are billed at a clear rate."),
    ("Can I keep the car for multiple days?", "Yes. We offer day-wise packages for visitors who want a car and driver through their stay."),
    ("Do I need to pay a deposit?", "A small advance may be asked for confirmation. We share this with your quote."),
]) + cta()
write("car-rental.html", "Car Rental with Driver in Mumbai | Efkay Cab", "Hire a car with driver in Mumbai by the hour or day. 4, 8 and 12 hour packages with fuel included.", b)

# ---------------------------------------------------------------- SIGHTSEEING
places = [
    ("Gateway of India", "landmark", "Colonaba waterfront monument and boat jetty."),
    ("Marine Drive", "waves", "Queen's Necklace promenade along the Arabian Sea."),
    ("CSMT Station", "train-front", "Victorian Gothic UNESCO heritage railway terminus."),
    ("Haji Ali Dargah", "building-2", "Islet mosque reached by a sea causeway."),
    ("Siddhivinayak Temple", "church", "One of Mumbai's most visited Ganesh temples."),
    ("Juhu Beach", "umbrella", "Sunset walks and Mumbai street food."),
    ("Bandra-Worli Sea Link", "sunset", "Cable-stayed bridge across Mahim Bay."),
    ("Elephanta Caves", "ship", "Rock-cut caves on an island, reached by ferry from the Gateway."),
]
pl = "".join(f'<article class="stop">{ph(n, i, "dark", "min-height:150px")}<div class="b"><h4>{n}</h4><p>{d}</p></div></article>' for n, i, d in places)
b = phero("Mumbai sightseeing by private car", "See the city's landmarks at your own pace with a comfortable AC car and a driver who knows the best order to visit.", "Mumbai Sightseeing")
b += f"""<section><div class="container">
<div class="sec-head center"><span class="tag">{I("map")} Tour packages</span><h2>Pick a tour, or build your own</h2></div>
<div class="g3">
<div class="pk"><div class="ib">{I("landmark")}</div><h3>South Mumbai heritage</h3><p>Half-day, about 4 to 5 hours</p>
<ul><li>{I("check")}Gateway of India</li><li>{I("check")}CSMT &amp; Fort area</li><li>{I("check")}Marine Drive</li><li>{I("check")}Haji Ali Dargah</li></ul><a class="btn btn-ghost" href="{wa('Hi Efkay Cab, I want the South Mumbai heritage tour.')}" target="_blank" rel="noopener">Get fare</a></div>
<div class="pk hot"><span class="badge">Popular</span><div class="ib">{I("sun")}</div><h3>Mumbai Darshan</h3><p>Full day, about 8 hours</p>
<ul><li>{I("check")}All South Mumbai highlights</li><li>{I("check")}Siddhivinayak Temple</li><li>{I("check")}Bandra-Worli Sea Link</li><li>{I("check")}Juhu Beach at sunset</li></ul><a class="btn btn-primary" href="{wa('Hi Efkay Cab, I want the full-day Mumbai Darshan tour.')}" target="_blank" rel="noopener">Get fare</a></div>
<div class="pk"><div class="ib">{I("moon-star")}</div><h3>Evening city lights</h3><p>About 3 to 4 hours</p>
<ul><li>{I("check")}Marine Drive at sunset</li><li>{I("check")}Chowpatty street food</li><li>{I("check")}Sea Link night drive</li><li>{I("check")}Bandra Bandstand</li></ul><a class="btn btn-ghost" href="{wa('Hi Efkay Cab, I want the evening Mumbai tour.')}" target="_blank" rel="noopener">Get fare</a></div>
</div></div></section>

<section class="sight"><div class="container">
<div class="head"><div style="max-width:620px"><span class="tag on-dark">{I("camera")} Places we cover</span><h2>Where your driver can take you</h2></div></div>
<div class="stops">{pl}</div></div></section>

<section><div class="container split">
<div><span class="tag">{I("route")} Sample itinerary</span><h2>A full day in the city</h2><p class="lead" style="margin:16px 0 28px">This is a typical Mumbai Darshan flow. Every tour can be reordered to suit you.</p>
<a class="btn btn-primary" href="{wa('Hi Efkay Cab, please share a Mumbai sightseeing plan.')}" target="_blank" rel="noopener">{WA_SVG} Customise my tour</a></div>
<div class="tl">
<div class="ev"><b>9:00 am</b><h4>Pickup &amp; Gateway of India</h4><p>Start early to beat crowds and traffic.</p></div>
<div class="ev"><b>11:00 am</b><h4>CSMT &amp; Marine Drive</h4><p>Photo stops and a sea breeze walk.</p></div>
<div class="ev"><b>1:00 pm</b><h4>Lunch break</h4><p>Your driver suggests clean, popular local spots.</p></div>
<div class="ev"><b>3:00 pm</b><h4>Haji Ali &amp; Siddhivinayak</h4><p>Dress modestly for religious places.</p></div>
<div class="ev" style="padding-bottom:0"><b>5:30 pm</b><h4>Sea Link &amp; Juhu sunset</h4><p>Drop at your hotel by evening.</p></div>
</div></div></section>
"""
b += faq([
    ("Is Elephanta Caves included?", "Elephanta is on an island and needs a ferry from the Gateway of India. Your driver can drop and pick you up there. Ferry tickets are paid separately."),
    ("Are entry tickets included?", "Entry tickets, ferry fares and guide fees are not part of the car fare. Your driver can help you buy them."),
    ("Can we change the itinerary?", "Yes. Tell us the places you want and we plan the best order based on traffic and timings."),
    ("What is the best time to start?", "Around 8:30 to 9:00 am works best for a full-day tour."),
]) + cta("Plan your Mumbai tour", "Tell us the places you want to see and your group size. We will share a plan and fare on WhatsApp.")
write("mumbai-sightseeing.html", "Mumbai Sightseeing Tour by Private Cab | Efkay Cab", "Private car sightseeing in Mumbai: Gateway of India, Marine Drive, Haji Ali, Siddhivinayak and more.", b)

# ---------------------------------------------------------------- AIRPORT
b = phero("Mumbai airport pickup &amp; drop", "On-time, fixed-fare transfers to and from Chhatrapati Shivaji Maharaj International Airport, day or night.", "Airport Transfer")
b += f"""<section><div class="container">
<div class="stat-row">
<div class="stat">{I("plane-landing")}<h4>Terminal 1</h4><p>Domestic arrivals and departures</p></div>
<div class="stat">{I("plane-takeoff")}<h4>Terminal 2</h4><p>International and domestic</p></div>
<div class="stat">{I("radar")}<h4>Flight tracking</h4><p>Pickup time adjusts to your flight</p></div>
<div class="stat">{I("moon-star")}<h4>24/7 service</h4><p>Midnight and early morning flights</p></div>
</div></div></section>

<section class="band"><div class="container split">
<div><span class="tag">{I("list-checks")} What to expect</span><h2>From landing to doorstep</h2>
<div class="tl" style="margin-top:34px">
<div class="ev"><b>Before you fly</b><h4>Share flight details</h4><p>Send your flight number, date and drop address.</p></div>
<div class="ev"><b>On landing</b><h4>Message your driver</h4><p>Driver name and number are shared in advance.</p></div>
<div class="ev"><b>At arrivals</b><h4>Meet &amp; greet</h4><p>Your driver helps with luggage and walks you to the car.</p></div>
<div class="ev" style="padding-bottom:0"><b>On the road</b><h4>Straight to your door</h4><p>A smooth, direct drive to your hotel or home.</p></div></div></div>
{ph("Airport arrivals pickup", "plane-landing", "", "min-height:520px")}
</div></section>

<section><div class="container">
<div class="sec-head"><span class="tag">{I("map-pin")} Areas we serve</span><h2>Drops across Mumbai &amp; MMR</h2></div>
<div class="g3">
<div class="info-card">{I("building-2")}<div><h4>South Mumbai</h4><p>Colaba, Nariman Point, Fort, Churchgate, Malabar Hill</p></div></div>
<div class="info-card">{I("briefcase")}<div><h4>Business districts</h4><p>BKC, Lower Parel, Powai, Andheri East, Goregaon</p></div></div>
<div class="info-card">{I("house")}<div><h4>Suburbs</h4><p>Bandra, Juhu, Borivali, Dadar, Chembur, Ghatkopar</p></div></div>
<div class="info-card">{I("train-front")}<div><h4>Navi Mumbai &amp; Thane</h4><p>Vashi, Nerul, Kharghar, Panvel, Thane</p></div></div>
<div class="info-card">{I("hotel")}<div><h4>Hotels</h4><p>Direct pickup and drop at any hotel</p></div></div>
<div class="info-card">{I("route")}<div><h4>Beyond Mumbai</h4><p>Pune, Lonavala, Alibaug and more directly from the airport</p></div></div>
</div></div></section>

<section class="fleet"><div class="container"><div class="sec-head center"><span class="tag">{I("car-front")} Vehicles</span><h2>Pick your airport ride</h2></div><div class="cars">{car_cards()}</div></div></section>
"""
b += faq([
    ("What if my flight is delayed?", "We track your flight and adjust the pickup. There is no extra charge for reasonable delays."),
    ("How long will the driver wait?", "Pickups include free waiting time after landing. Details are shared with your quote."),
    ("Where will I meet the driver?", "At the arrivals exit, with your name on a board. We also share the driver's phone number."),
    ("Are airport parking and toll charges included?", "Airport entry or parking fees and tolls, where applicable, are mentioned clearly in your fare."),
]) + cta("Book your airport transfer", "Send flight number, date and drop address. We confirm your driver in minutes.")
write("airport-transfer.html", "Mumbai Airport Pickup & Drop Taxi | Efkay Cab", "Fixed-fare airport pickup and drop in Mumbai. Meet and greet, flight tracking, 24/7 service for T1 and T2.", b)

# ---------------------------------------------------------------- OUTSTATION
routes = [
    ("Pune", "building", "~150 km", "3 to 4 hrs", "Expressway drive"),
    ("Lonavala & Khandala", "trees", "~85 km", "2 to 3 hrs", "Hill station getaway"),
    ("Alibaug", "sailboat", "~95 km", "2.5 to 3.5 hrs", "Beaches and forts"),
    ("Nashik", "grape", "~170 km", "4 to 5 hrs", "Temples and vineyards"),
    ("Shirdi", "church", "~250 km", "5 to 6 hrs", "Pilgrimage trip"),
    ("Mahabaleshwar", "mountain", "~250 km", "5 to 6 hrs", "Strawberry farms and viewpoints"),
    ("Goa", "tree-palm", "~590 km", "10 to 12 hrs", "Multi-day holiday"),
    ("Gujarat (Surat, Vadodara)", "map", "On request", "Varies", "Business and family trips"),
]
rc = "".join(f'<div class="info-card">{I(i)}<div><h4>Mumbai to {n}</h4><p>{d}</p><p style="margin-top:6px;font-weight:600;color:var(--ink)">{km} &middot; {t}</p><a href="{wa("Hi Efkay Cab, I need an outstation cab Mumbai to " + n)}" target="_blank" rel="noopener">Get fare</a></div></div>' for n, i, km, t, d in routes)
b = phero("Outstation cabs from Mumbai", "Comfortable one-way and round-trip cabs for weekend breaks, pilgrimages, weddings and business travel.", "Outstation")
b += f"""<section><div class="container">
<div class="sec-head"><span class="tag">{I("map")} Popular routes</span><h2>Where do you want to go?</h2><p class="lead">Distance and time are approximate and change with traffic and weather. We quote the exact fare for your date.</p></div>
<div class="g2">{rc}</div></div></section>

<section class="band"><div class="container">
<div class="sec-head center"><span class="tag">{I("repeat")} Trip types</span><h2>One way or round trip</h2></div>
<div class="g2">
<div class="pk"><div class="ib">{I("arrow-right")}</div><h3>One-way drop</h3><p>Pay only for your journey to the destination.</p>
<ul><li>{I("check")}Ideal for relocations and flights</li><li>{I("check")}Fixed fare, no return charge on selected routes</li><li>{I("check")}Pick any city or address</li></ul><a class="btn btn-ghost" href="{wa('Hi Efkay Cab, I need a one-way outstation cab.')}" target="_blank" rel="noopener">Get fare</a></div>
<div class="pk hot"><div class="ib">{I("repeat")}</div><h3>Round trip</h3><p>Keep the same car and driver for your whole trip.</p>
<ul><li>{I("check")}Day-wise kilometre packages</li><li>{I("check")}Driver stays with you at the destination</li><li>{I("check")}Flexible local sightseeing</li></ul><a class="btn btn-primary" href="{wa('Hi Efkay Cab, I need a round-trip outstation cab.')}" target="_blank" rel="noopener">Get fare</a></div>
</div></div></section>

<section><div class="container split rev">
<div><span class="tag">{I("circle-check")} What's included</span><h2>What you get on every trip</h2>
<ul class="checks" style="margin-top:20px">
<li>{I("check")}<div><b>Experienced highway driver</b><span>Comfortable on long routes, ghats and night drives.</span></div></li>
<li>{I("check")}<div><b>Fuel and car costs</b><span>Fuel is built into the per-kilometre fare.</span></div></li>
<li>{I("check")}<div><b>Clear extras</b><span>Tolls, parking, state tax and driver allowance are stated upfront.</span></div></li>
<li>{I("check")}<div><b>Rest stops</b><span>Breaks for chai, meals and photo stops along the way.</span></div></li></ul></div>
{ph("Scenic highway road trip", "mountain", "", "min-height:480px")}
</div></section>

<section class="fleet"><div class="container"><div class="sec-head center"><span class="tag">{I("car-front")} Vehicles</span><h2>Cars for long drives</h2></div><div class="cars">{car_cards()}</div></div></section>
"""
b += faq([
    ("How is the outstation fare calculated?", "Fares depend on distance, car type, trip duration and route. We share the full fare before you confirm."),
    ("Do you charge driver allowance?", "Overnight stays may include a driver allowance. We tell you the exact amount in the quote."),
    ("Can we stop at multiple places?", "Yes. Share your stops and we add them to the plan."),
    ("Are tolls included?", "Tolls and parking are charged as per actuals unless stated otherwise in your quote."),
]) + cta("Plan your outstation trip", "Share your destination and dates. We reply with the best car and fare.")
write("outstation.html", "Outstation Cabs from Mumbai: Pune, Lonavala, Nashik, Goa | Efkay Cab", "One-way and round-trip outstation taxi from Mumbai to Pune, Lonavala, Alibaug, Nashik, Shirdi, Goa and more.", b)

# ---------------------------------------------------------------- FLEET
tt = f"""<article class="car">{ph("Tempo Traveller photo", "bus")}<h4>Tempo Traveller</h4><p class="eg">12 to 17 seater</p><ul><li>{I("users")}12 to 17 seats</li><li>{I("luggage")}Large luggage space</li><li>{I("snowflake")}AC</li></ul><a class="btn btn-ghost btn-sm" href="{wa('Hi Efkay Cab, I want to book a Tempo Traveller')}" target="_blank" rel="noopener">Book this vehicle</a></article>"""
b = phero("Our fleet", "Clean, air-conditioned cars for every trip and group size, all driven by professional chauffeurs.", "Fleet")
b += f"""<section><div class="container"><div class="cars">{car_cards()}{tt}</div>
<p class="note">{I("info")} Models shown are examples. You get the listed car or a similar one in the same class.</p></div></section>
<section class="band"><div class="container">
<div class="sec-head center"><span class="tag">{I("shield-check")} Standards</span><h2>Every car, every trip</h2></div>
<div class="stat-row">
<div class="stat">{I("sparkles")}<h4>Cleaned daily</h4><p>Interior and exterior cleaned before each trip.</p></div>
<div class="stat">{I("wrench")}<h4>Regularly serviced</h4><p>Routine checks for brakes, tyres and AC.</p></div>
<div class="stat">{I("file-check")}<h4>Valid papers</h4><p>Permits, insurance and registration kept current.</p></div>
<div class="stat">{I("map-pinned")}<h4>Trip details shared</h4><p>Driver and car number sent before pickup.</p></div>
</div></div></section>""" + cta("Not sure which car to pick?", "Tell us your group size and luggage. We will suggest the best fit.")
write("fleet.html", "Our Fleet: Sedan, SUV, Innova, Tempo Traveller | Efkay Cab", "Choose from hatchback, sedan, Ertiga, Innova Crysta and Tempo Traveller for your Mumbai trip.", b)

# ---------------------------------------------------------------- ABOUT
b = phero("About Efkay Cab", "A Mumbai cab service built on punctual pickups, honest fares and drivers who treat every rider like a guest.", "About")
b += f"""<section><div class="container split">
{ph("Efkay Cab team or office", "users", "", "min-height:460px")}
<div><span class="tag">{I("heart-handshake")} Our story</span><h2>Local to Mumbai. Serious about service.</h2>
<p class="lead" style="margin:16px 0">We started with a simple idea: getting a cab in Mumbai should not mean negotiating fares or waiting without information.</p>
<p>Today we handle airport transfers, city tours, car rentals and long-distance trips with the same promise: a clean car, a courteous driver and a fare agreed in advance.</p></div>
</div></section>
<section class="why"><div class="container">
<div class="sec-head center"><span class="tag on-dark">{I("award")} What we stand for</span><h2>Our promises</h2></div>
<div class="why-list" style="grid-template-columns:repeat(4,1fr)">
<div>{I("clock")}<h4>Punctuality</h4><p>We arrive before you do.</p></div>
<div>{I("wallet")}<h4>Transparency</h4><p>Fares and extras explained upfront.</p></div>
<div>{I("shield-check")}<h4>Safety</h4><p>Verified drivers and checked cars.</p></div>
<div>{I("smile")}<h4>Courtesy</h4><p>Respectful, helpful service.</p></div>
</div></div></section>""" + cta("Ride with us", "Message us for your next trip in Mumbai or beyond.")
write("about.html", "About Efkay Cab | Mumbai Cab Service", "Learn about Efkay Cab, a Mumbai cab service for airport transfers, sightseeing, car rental and outstation trips.", b)

# ---------------------------------------------------------------- CONTACT
b = phero("Contact us", "Message, call or send a request. We reply fast, day or night.", "Contact")
b += f"""<section><div class="container contact-grid">
<div>
<h2 style="margin-bottom:24px">Talk to us</h2>
<div style="display:grid;gap:16px">
<div class="info-card">{WA_SVG}<div><h4>WhatsApp</h4><p>Fastest way to get a fare.</p><a href="{wa()}" target="_blank" rel="noopener">Chat now</a></div></div>
<div class="info-card">{I("phone")}<div><h4>Phone</h4><p>Call anytime, 24/7.</p><a href="tel:+{PHONE}">{DISPLAY}</a></div></div>
<div class="info-card">{I("mail")}<div><h4>Email</h4><p>For quotes and corporate accounts.</p><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
<div class="info-card">{I("map-pin")}<div><h4>Service area</h4><p>Mumbai, Navi Mumbai, Thane and outstation.</p></div></div>
</div></div>
<div class="form-card"><h3>Send a booking request</h3><p>This opens WhatsApp with your details filled in.</p>
<form data-enquiry><div class="fgrid">
<div class="fld"><label for="c-n">Your name</label><input id="c-n" name="Name" required></div>
<div class="fld"><label for="c-p">Phone</label><input id="c-p" name="Phone" type="tel" required></div>
<div class="fld"><label for="c-s">Service</label><select id="c-s" name="Service"><option>Airport transfer</option><option>Car rental</option><option>Mumbai sightseeing</option><option>Outstation</option></select></div>
<div class="fld"><label for="c-c">Vehicle</label><select id="c-c" name="Vehicle"><option>Hatchback</option><option>Sedan</option><option>Ertiga / SUV</option><option>Innova Crysta</option><option>Tempo Traveller</option></select></div>
<div class="fld"><label for="c-d">Date</label><input id="c-d" name="Date" type="date"></div>
<div class="fld"><label for="c-t">Time</label><input id="c-t" name="Time" type="time"></div>
<div class="fld full"><label for="c-m">Pickup, drop and notes</label><textarea id="c-m" name="Details" rows="4"></textarea></div>
</div><button class="btn btn-wa" type="submit" style="width:100%">{WA_SVG} Send on WhatsApp</button></form></div>
</div></section>
<section class="band"><div class="container">{ph("Map: add Google Maps embed here", "map-pin", "", "min-height:340px")}</div></section>"""
write("contact.html", "Contact Efkay Cab | Book a Cab in Mumbai", "Contact Efkay Cab by WhatsApp, phone or email to book airport transfers, sightseeing, car rental and outstation cabs in Mumbai.", b)
