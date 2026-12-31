// Show random videos from videos.json: two on wide screens, one on phones.
// Nothing loads from YouTube's player until the visitor presses play.
(async () => {
  const section = document.getElementById("watch");
  const box = document.getElementById("random-videos");
  let data;
  try {
    data = await (await fetch("videos.json", { cache: "no-cache" })).json();
  } catch {
    return; // section stays hidden
  }
  // Videos with a written guide get a link to it.
  const guides = await fetch("guides.json", { cache: "no-cache" }).then(r => r.json()).catch(() => ({}));
  const hidden = new Set(data.hidden || []);
  const pool = data.videos.filter(v => !hidden.has(v.id));
  const count = Math.min(matchMedia("(max-width:560px)").matches ? 1 : 2, pool.length);
  for (let i = 0; i < count; i++) {
    const v = pool.splice(Math.floor(Math.random() * pool.length), 1)[0];
    const figure = document.createElement("figure");
    const button = document.createElement("button");
    button.type = "button";
    button.className = "vid";
    button.setAttribute("aria-label", "Play video: " + v.title);
    const img = document.createElement("img");
    // The large preview is sharper but not every video has one.
    img.onerror = () => { img.onerror = null; img.src = `https://i.ytimg.com/vi/${v.id}/hqdefault.jpg`; };
    img.src = `https://i.ytimg.com/vi/${v.id}/maxresdefault.jpg`;
    img.alt = "";
    button.append(img);
    button.onclick = () => {
      const frame = document.createElement("iframe");
      frame.className = "vid";
      frame.src = `https://www.youtube-nocookie.com/embed/${v.id}?autoplay=1&rel=0&playsinline=1`;
      frame.title = v.title;
      frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      frame.referrerPolicy = "strict-origin-when-cross-origin";
      button.replaceWith(frame);
    };
    const caption = document.createElement("figcaption");
    caption.textContent = v.title;
    figure.append(button, caption);
    if (guides[v.id]) {
      const link = document.createElement("a");
      link.href = `guides/${guides[v.id]}/`;
      link.textContent = "Read the steps";
      figure.append(link);
    }
    box.append(figure);
  }
  if (count) section.hidden = false;
})();
