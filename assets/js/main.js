(function () {
  var WA = "919867588748"; // TODO: replace with the real WhatsApp number (country code + number, no + or spaces)

  function wa(text) {
    return "https://wa.me/" + WA + "?text=" + encodeURIComponent(text);
  }

  if (window.lucide) lucide.createIcons();

  // mobile menu
  var burger = document.querySelector(".burger");
  var menu = document.querySelector(".menu");
  if (burger && menu) {
    burger.addEventListener("click", function () {
      var open = menu.classList.toggle("open");
      burger.setAttribute("aria-expanded", open);
    });
  }

  // booking tabs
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
      tabs.forEach(function (b) { b.classList.remove("on"); b.setAttribute("aria-selected", "false"); });
      btn.classList.add("on");
      btn.setAttribute("aria-selected", "true");
      current = btn.getAttribute("data-type");
      var t = btn.getAttribute("data-type");
      pickLabel.textContent = "Pickup location";
      dropLabel.textContent = "Drop location";
      dropInput.placeholder = "Where to?";
      dropFld.classList.remove("hide");
      if (t === "Car rental") {
        dropLabel.textContent = "Package";
        dropInput.placeholder = "e.g. 8 hrs / 80 km";
      } else if (t === "Mumbai sightseeing") {
        dropLabel.textContent = "Places to visit";
        dropInput.placeholder = "e.g. Gateway of India";
      } else if (t === "Airport transfer") {
        pickLabel.textContent = "Pickup (or terminal)";
      } else if (t === "Outstation") {
        dropLabel.textContent = "Destination";
        dropInput.placeholder = "e.g. Pune, Lonavala";
      }
    }
    tabs.forEach(function (b) { b.addEventListener("click", function () { setTab(b); }); });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var lines = [
        "Hi Fateh Cab, I would like to book a cab.",
        "Service: " + current,
        "Pickup: " + (d.get("pick") || "-"),
        (dropLabel.textContent) + ": " + (d.get("drop") || "-"),
        "Date: " + (d.get("date") || "-"),
        "Time: " + (d.get("time") || "-"),
        "Vehicle: " + (d.get("car") || "-")
      ];
      window.open(wa(lines.join("\n")), "_blank", "noopener");
    });
  }

  // generic enquiry forms -> WhatsApp
  document.querySelectorAll("[data-enquiry]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(f);
      var lines = ["Hi Fateh Cab, I have an enquiry."];
      d.forEach(function (v, k) { if (v) lines.push(k + ": " + v); });
      window.open(wa(lines.join("\n")), "_blank", "noopener");
    });
  });

  // prevent past dates
  var today = new Date().toISOString().split("T")[0];
  document.querySelectorAll('input[type="date"]').forEach(function (i) { i.min = today; });

  var y = document.getElementById("yr");
  if (y) y.textContent = new Date().getFullYear();
})();
