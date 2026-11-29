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

  // prevent past dates
  var today = new Date();
  var iso = today.getFullYear() + "-" + String(today.getMonth() + 1).padStart(2, "0") + "-" + String(today.getDate()).padStart(2, "0");
  document.querySelectorAll('input[type="date"]').forEach(function (i) { i.min = iso; });

  var y = document.getElementById("yr");
  if (y) y.textContent = today.getFullYear();
})();
