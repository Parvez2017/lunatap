// Lunatap landing page: copy buttons, nav state, loop tabs, and tool calls synced to the phone video.

(() => {
  // Copy the install command.
  document.querySelectorAll("[data-copy]").forEach((button) => {
    button.addEventListener("click", async () => {
      const root = button.closest("[data-copy-root]");
      const text = root?.querySelector("[data-copy-text]")?.textContent?.trim() ?? "";
      const label = button.querySelector("[data-copy-label]");
      try {
        await navigator.clipboard.writeText(text);
        button.classList.add("is-copied");
        if (label) label.textContent = "Copied";
      } catch {
        if (label) label.textContent = "Select ⌘C";
        const range = document.createRange();
        range.selectNodeContents(root.querySelector("[data-copy-text]"));
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
      }
      setTimeout(() => {
        button.classList.remove("is-copied");
        if (label) label.textContent = "Copy";
      }, 1800);
    });
  });

  // Nav turns light once the hero has scrolled away.
  const nav = document.querySelector("[data-nav]");
  const hero = document.querySelector(".hero");
  if (nav && hero && "IntersectionObserver" in window) {
    new IntersectionObserver(
      ([entry]) => nav.classList.toggle("is-scrolled", !entry.isIntersecting),
      { rootMargin: "-72px 0px 0px 0px" }
    ).observe(hero);
  }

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

  // Tool calls light up in step with the real recording on the phone.
  const video = document.querySelector("[data-phone]");
  const calls = [...document.querySelectorAll(".calls li")];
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
    };
    video.addEventListener("timeupdate", sync);
    sync();

    // Reduced motion: show the finished state, don't autoplay.
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      video.removeAttribute("autoplay");
      video.pause();
    }
  }

  // Hide the launch video section until the file exists.
  const launch = document.querySelector("[data-launch]");
  if (launch) {
    launch.addEventListener("error", () => {}, true);
    const source = launch.querySelector("source");
    source?.addEventListener("error", () => {
      document.getElementById("video")?.setAttribute("hidden", "");
    });
  }
})();
