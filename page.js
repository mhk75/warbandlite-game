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
  const form = $("form"), note = $("say"), send = form.querySelector("button[type=submit]");
  const key = /^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(R.feedback || "") ? R.feedback : "";
  const tell = words => { note.textContent = words; note.hidden = false; };
  // the free plan takes no files, so the end of Player.log goes as text
  const endOf = async file => (await file.slice(-10000).text()).replace(/^\uFFFD+/, "");

  form.addEventListener("submit", async e => {
    e.preventDefault();
    if (!key) return tell(note.dataset.off);
    send.disabled = true;
    tell(note.dataset.wait);
    const stop = new AbortController(), late = setTimeout(() => stop.abort(), 40000);
    try {
      const said = { access_key: key, subject: "Warlords of Alborz feedback", from_name: "Warlords of Alborz" };
      for (const [name, value] of new FormData(form)) if (value) said[name] = value;
      if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(said.contact || "")) said.email = said.contact;
      said.version = R.version || "";
      said.page = document.documentElement.lang;
      const file = $("log").files[0];
      if (file) said["end of " + file.name] = await endOf(file);
      const answer = await fetch("https://api.web3forms.com/submit", {
        method: "POST", signal: stop.signal, body: JSON.stringify(said),
        headers: { "Content-Type": "application/json", Accept: "application/json" }
      });
      if (!answer.ok || !(await answer.json()).success) throw new Error("refused: " + answer.status);
      form.reset();
      location.href = new URL("thanks.html", location.href.split(/[?#]/)[0]).href;
    } catch (wrong) {
      console.warn(wrong);
      tell(note.dataset.fail);
    } finally {
      clearTimeout(late);
      send.disabled = false;
    }
  });
}
