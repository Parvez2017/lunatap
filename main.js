// Lunatap landing page: copy buttons, nav state, loop tabs, logo marquee,
// card spotlight, and tool calls synced to the phone recording.

(() => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Copy the install command.
  document.querySelectorAll("[data-copy]").forEach((button) => {
    button.addEventListener("click", async () => {
      const root = button.closest("[data-copy-root]");
      const code = root?.querySelector("[data-copy-text]");
      const label = button.querySelector("[data-copy-label]");
      try {
        await navigator.clipboard.writeText(code?.textContent?.trim() ?? "");
        button.classList.add("is-copied");
        if (label) label.textContent = "Copied";
      } catch {
        const range = document.createRange();
        range.selectNodeContents(code);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        if (label) label.textContent = "Press ⌘C";
      }
      setTimeout(() => {
        button.classList.remove("is-copied");
        if (label) label.textContent = "Copy";
      }, 1800);
    });
  });

  // Nav gets a backdrop once the page scrolls.
  const nav = document.querySelector("[data-nav]");
  const onScroll = () => nav?.classList.toggle("is-scrolled", window.scrollY > 8);
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // The loop: accessible tabs (arrow keys move between them).
  const tablist = document.querySelector("[data-tabs] [role=tablist]");
  if (tablist) {
    const tabs = [...tablist.querySelectorAll("[role=tab]")];
    const select = (tab, focus = false) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      });
      if (focus) tab.focus();
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener("click", () => select(tab));
      tab.addEventListener("keydown", (e) => {
        const step = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (step) {
          e.preventDefault();
          select(tabs[(i + step + tabs.length) % tabs.length], true);
        }
      });
    });
  }

  // Marquee: duplicate the logos once so the loop is seamless.
  document.querySelectorAll("[data-marquee] .marquee-track").forEach((track) => {
    [...track.children].forEach((item) => {
      const copy = item.cloneNode(true);
      copy.setAttribute("aria-hidden", "true");
      track.appendChild(copy);
    });
  });

  // Card spotlight follows the cursor.
  document.querySelectorAll("[data-spotlight] .card").forEach((card) => {
    card.addEventListener("pointermove", (e) => {
      const r = card.getBoundingClientRect();
      card.style.setProperty("--mx", `${e.clientX - r.left}px`);
      card.style.setProperty("--my", `${e.clientY - r.top}px`);
    });
  });

  // Tool calls light up in step with the real recording on the phone.
  const video = document.querySelector("[data-phone]");
  const calls = [...document.querySelectorAll(".calls li")];
  const result = document.querySelector("[data-result]");
  if (video && calls.length) {
    const times = calls.map((li) => parseFloat(li.dataset.at));
    let last = -1;
    const sync = () => {
      const t = video.currentTime;
      let active = 0;
      times.forEach((at, i) => { if (t >= at) active = i; });
      if (active === last) return;
      last = active;
      calls.forEach((li, i) => {
        li.classList.toggle("is-active", i === active);
        li.classList.toggle("is-done", i < active);
      });
      result?.classList.toggle("is-waiting", active < calls.length - 2);
    };
    video.addEventListener("timeupdate", sync);
    sync();
    if (reduceMotion) {
      video.removeAttribute("autoplay");
      video.pause();
    }
  }

  // Hide the launch video section if the file is missing.
  const source = document.querySelector("[data-launch] source");
  source?.addEventListener("error", () => document.getElementById("video")?.setAttribute("hidden", ""));
})();
