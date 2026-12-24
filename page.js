"use strict";
{
  const $ = id => document.getElementById(id), R = window.RELEASE || {}, fa = document.documentElement.lang === "fa";

  // ---- which version this is ----
  document.querySelectorAll("[data-r]").forEach(e => { if (R[e.dataset.r]) e.textContent = R[e.dataset.r]; });
  if (R.megabytes) document.querySelectorAll(".mb").forEach(e => { e.textContent = R.megabytes.toLocaleString(fa ? "fa-IR" : "en"); });
  if (R.date) {
    const [y, m, d] = R.date.split("-").map(Number);
    $("date").textContent = new Date(y, m - 1, d).toLocaleDateString(fa ? "fa-IR" : "en-GB", { day: "numeric", month: "long", year: "numeric" });
  }

  // ---- the film ----
  const film = $("film"), stop = $("pause");
  const say = () => { stop.textContent = film.paused ? stop.dataset.play : stop.dataset.pause; };
  film.addEventListener("play", say);
  film.addEventListener("pause", say);
  stop.addEventListener("click", () => { if (film.paused) film.play().catch(say); else film.pause(); });
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) say();
  else { film.play().catch(say); }

  // ---- the screens ----
  const reel = $("reel"), shots = [...reel.children];
  const step = by => {
    const from = reel.getBoundingClientRect(), rtl = getComputedStyle(reel).direction === "rtl";
    const near = shots.map((s, i) => { const b = s.getBoundingClientRect(); return [Math.abs(rtl ? from.right - b.right : b.left - from.left), i]; }).sort((a, b) => a[0] - b[0])[0][1];
    shots[Math.max(0, Math.min(shots.length - 1, near + by))].scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "nearest", inline: "start" });
  };
  $("prev").addEventListener("click", () => step(-1));
  $("next").addEventListener("click", () => step(1));

  // ---- the feedback ----
  const form = $("form"), note = $("say");
  $("version").value = R.version || "";
  $("nextpage").value = new URL("thanks.html", location.href.split(/[?#]/)[0]).href;
  if (R.feedback) form.action = "https://formsubmit.co/" + R.feedback;
  form.addEventListener("submit", e => {
    const file = $("log").files[0], tooBig = file && file.size > 9e6;
    if (R.feedback && !tooBig) return;
    e.preventDefault();
    note.textContent = tooBig ? note.dataset.big : note.dataset.off;
    note.hidden = false;
  });
}
