(function () {
  var WA = "919867588748"; // TODO: replace with the real WhatsApp number (country code + number, no + or spaces)
  var REF_PREFIX = "EC";

  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

  function fmtDate(v) {
    if (!v) return "-";
    var p = v.split("-");
    return parseInt(p[2], 10) + " " + MONTHS[parseInt(p[1], 10) - 1] + " " + p[0];
  }

  function fmtTime(v) {
    if (!v) return "-";
    var p = v.split(":");
    var h = parseInt(p[0], 10);
    var ap = h >= 12 ? "PM" : "AM";
    h = h % 12 || 12;
    return h + ":" + p[1] + " " + ap;
  }

  function makeRef() {
    var chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
    var out = "";
    for (var i = 0; i < 6; i++) out += chars.charAt(Math.floor(Math.random() * chars.length));
    return REF_PREFIX + "-" + out;
  }

  // Builds the ride request message sent to WhatsApp
  function buildMessage(d, service) {
    var dropLine = "\uD83C\uDFC1 Drop: " + (d.get("drop") || "-");
    if (service === "Car rental") dropLine = "\uD83D\uDCE6 Package: " + (d.get("drop") || "-");
    if (service === "Mumbai sightseeing") dropLine = "\uD83D\uDDFA\uFE0F Places: " + (d.get("drop") || "-");

    var lines = [
      "\uD83D\uDE96 New Ride Request \u2014 Ref " + makeRef(),
      "",
      "Hello Driver, a customer has requested a cab:",
      "",
      "\uD83E\uDDED Service: " + service,
      "\uD83D\uDC64 Customer: " + (d.get("name") || "-"),
      "\uD83D\uDCDE Phone: " + (d.get("phone") || "-"),
      "\uD83D\uDCCD Pickup: " + (d.get("pick") || "-"),
      dropLine,
      "\uD83D\uDCC5 Date: " + fmtDate(d.get("date")),
      "\u23F0 Time: " + fmtTime(d.get("time")),
      "\uD83D\uDC65 Passengers: " + (d.get("pax") || "-"),
      "\uD83D\uDE98 Vehicle: " + (d.get("car") || "-")
    ];
    var notes = (d.get("notes") || "").trim();
    if (notes) lines.push("\uD83D\uDCDD Notes: " + notes);
    lines.push("", "Please reply YES to accept, or share your fare quote. Pricing will be finalised with the customer on WhatsApp.");
    return lines.join("\n");
  }

  function open(text) {
    window.open("https://wa.me/" + WA + "?text=" + encodeURIComponent(text), "_blank", "noopener");
  }

  if (window.lucide) lucide.createIcons();

  // mobile menu
  var burger = document.querySelector(".burger");
  var menu = document.querySelector(".menu");
  if (burger && menu) {
    burger.addEventListener("click", function () {
      var isOpen = menu.classList.toggle("open");
      burger.setAttribute("aria-expanded", isOpen);
    });
  }

  // booking card (home page)
  var book = document.querySelector("[data-book]");
  if (book) {
    var tabs = book.querySelectorAll(".tabs button");
    var form = book.querySelector("form");
    var current = "Airport transfer";
    var dropFld = form.querySelector('[data-f="drop"]');
    var pickLabel = form.querySelector('[data-f="pick"] label');
    var dropLabel = dropFld.querySelector("label");
    var dropInput = dropFld.querySelector("input");

    function setTab(btn) {
      tabs.forEach(function (b) {
        b.classList.remove("on");
        b.setAttribute("aria-selected", "false");
      });
      btn.classList.add("on");
      btn.setAttribute("aria-selected", "true");
      current = btn.getAttribute("data-type");
      pickLabel.textContent = "Pickup location";
      dropLabel.textContent = "Drop location";
      dropInput.placeholder = "Where to?";
      if (current === "Car rental") {
        dropLabel.textContent = "Package";
        dropInput.placeholder = "e.g. 8 hrs / 80 km";
      } else if (current === "Mumbai sightseeing") {
        dropLabel.textContent = "Places to visit";
        dropInput.placeholder = "e.g. Gateway of India";
      } else if (current === "Airport transfer") {
        pickLabel.textContent = "Pickup (or terminal)";
      } else if (current === "Outstation") {
        dropLabel.textContent = "Destination";
        dropInput.placeholder = "e.g. Pune, Lonavala";
      }
    }
    tabs.forEach(function (b) {
      b.addEventListener("click", function () { setTab(b); });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      open(buildMessage(new FormData(form), current));
    });
  }

  // contact page form
  document.querySelectorAll("[data-enquiry]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(f);
      open(buildMessage(d, d.get("service") || "Cab booking"));
    });
  });


  // pickup location suggestions (AJAX, Photon/OpenStreetMap, biased to Mumbai)
  var LOCAL = [
    { t: "Mumbai Airport T2 (International)", s: "Chhatrapati Shivaji Maharaj International Airport" },
    { t: "Mumbai Airport T1 (Domestic)", s: "Santacruz East, Mumbai" },
    { t: "Navi Mumbai International Airport", s: "Ulwe, Navi Mumbai" },
    { t: "Chhatrapati Shivaji Maharaj Terminus (CSMT)", s: "Fort, Mumbai" },
    { t: "Mumbai Central Railway Station", s: "Mumbai" },
    { t: "Lokmanya Tilak Terminus (LTT)", s: "Kurla, Mumbai" }
  ];
  document.querySelectorAll("input[data-suggest]").forEach(function (inp) {
    var box = document.createElement("ul");
    box.className = "sug";
    box.hidden = true;
    box.setAttribute("role", "listbox");
    inp.parentNode.appendChild(box);
    var timer, ctrl, idx = -1;

    function hide() { box.hidden = true; idx = -1; }
    function render(items) {
      box.innerHTML = "";
      items.forEach(function (it) {
        var li = document.createElement("li");
        li.setAttribute("role", "option");
        li.appendChild(document.createTextNode(it.t));
        if (it.s) { var sm = document.createElement("small"); sm.textContent = it.s; li.appendChild(sm); }
        li.addEventListener("mousedown", function (e) {
          e.preventDefault();
          inp.value = it.s && it.t.indexOf(",") < 0 && it.v !== false ? it.t + ", " + it.s : it.t;
          hide();
        });
        box.appendChild(li);
      });
      box.hidden = !items.length;
      idx = -1;
    }
    function fetchSug(q) {
      var local = LOCAL.filter(function (l) { return (l.t + " " + l.s).toLowerCase().indexOf(q.toLowerCase()) > -1; });
      if (ctrl) ctrl.abort();
      ctrl = window.AbortController ? new AbortController() : null;
      var url = "https://photon.komoot.io/api/?limit=6&lang=en&lat=19.076&lon=72.8777&bbox=72.7,18.85,73.3,19.6&q=" + encodeURIComponent(q);
      render(local);
      fetch(url, ctrl ? { signal: ctrl.signal } : {})
        .then(function (r) { return r.json(); })
        .then(function (g) {
          var seen = {}, out = local.slice();
          (g.features || []).forEach(function (f) {
            var p = f.properties || {};
            var title = p.name || p.street || "";
            if (!title) return;
            var sub = [p.street && p.name ? p.street : "", p.suburb || p.district, p.city || p.county, p.state].filter(Boolean).join(", ");
            var key = title + sub;
            if (seen[key]) return;
            seen[key] = 1;
            out.push({ t: title, s: sub });
          });
          render(out.slice(0, 8));
        })
        .catch(function () { /* offline or aborted: keep local suggestions */ });
    }
    inp.addEventListener("input", function () {
      clearTimeout(timer);
      var q = inp.value.trim();
      if (q.length < 3) { hide(); return; }
      timer = setTimeout(function () { fetchSug(q); }, 300);
    });
    inp.addEventListener("keydown", function (e) {
      var li = box.querySelectorAll("li");
      if (box.hidden || !li.length) return;
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        idx = (idx + (e.key === "ArrowDown" ? 1 : -1) + li.length) % li.length;
        li.forEach(function (x, i) { x.classList.toggle("on", i === idx); });
      } else if (e.key === "Enter" && idx > -1) {
        e.preventDefault();
        li[idx].dispatchEvent(new MouseEvent("mousedown"));
      } else if (e.key === "Escape") { hide(); }
    });
    inp.addEventListener("blur", function () { setTimeout(hide, 150); });
  });


  // passengers: tap to pick 1-17, or type
  document.querySelectorAll("input[data-pax]").forEach(function (inp) {
    var box = document.createElement("ul");
    box.className = "sug pax";
    box.hidden = true;
    inp.parentNode.appendChild(box);
    for (var n = 1; n <= 17; n++) {
      (function (n) {
        var li = document.createElement("li");
        li.textContent = n + (n === 1 ? " passenger" : " passengers");
        li.addEventListener("mousedown", function (e) {
          e.preventDefault();
          inp.value = n;
          box.hidden = true;
        });
        box.appendChild(li);
      })(n);
    }
    function show() { box.hidden = false; }
    inp.addEventListener("focus", show);
    inp.addEventListener("click", show);
    inp.addEventListener("input", function () { box.hidden = true; });
    inp.addEventListener("blur", function () { setTimeout(function () { box.hidden = true; }, 150); });
    inp.addEventListener("keydown", function (e) { if (e.key === "Escape") box.hidden = true; });
  });

  // prevent past dates
  var today = new Date();
  var iso = today.getFullYear() + "-" + String(today.getMonth() + 1).padStart(2, "0") + "-" + String(today.getDate()).padStart(2, "0");
  document.querySelectorAll('input[type="date"]').forEach(function (i) { i.min = iso; });

  var y = document.getElementById("yr");
  if (y) y.textContent = today.getFullYear();
})();
