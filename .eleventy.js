module.exports = function (eleventyConfig) {
  // The scoreboard lives with the agent, because the agent writes it. The
  // site reads it. Nobody edits it by hand.
  // 21 December 2026: the stylesheet's address carries a fingerprint of its
  // contents, so a browser never shows a new page with last week's styles.
  eleventyConfig.addGlobalData("cssv", () =>
    require("crypto").createHash("md5").update(require("fs").readFileSync("src/css/style.css")).digest("hex").slice(0, 8));
  eleventyConfig.addGlobalData("predictions", () => {
    const fs = require("fs");
    const path = require("path");
    const file = path.join(__dirname, "agent", "predictions.json");
    try {
      return JSON.parse(fs.readFileSync(file, "utf-8"));
    } catch (e) {
      return [];
    }
  });

  eleventyConfig.addFilter("byStatus", (rows, status) =>
    (rows || []).filter((r) => r.status === status)
  );

  eleventyConfig.addPassthroughCopy("src/css");
  // Files served as-is at the site root (search engine verification).
  eleventyConfig.addPassthroughCopy({ "src/static": "/" });

  // Which kind page a post belongs to, from its form (or Breaking).
  const KIND = { five_years: "five-years", response: "responses", top_ten: "top-tens",
    technical: "how-it-works", fiction: "serial", how_to: "how-to", obituary: "obituaries",
    learnt: "learnt" };
  // Where a post's kind lives. Heresies, satire and the museum have pages of
  // their own (25 November 2026); everything else is under /kinds/.
  const SECTION = { heresy: "/heresies/", satire: "/nonsense/", obituary: "/museum/", experiment: "/experiments/" };
  eleventyConfig.addFilter("kindurl", (form, provenance) => {
    if (SECTION[form]) return SECTION[form];
    const k = KIND[form] || (provenance === "conversation" ? "breaking" : (form ? "" : "responses"));
    return k === "breaking" ? "/breaking/" : "/kinds/" + k + "/";
  });
  // One page from a collection by its address, for the hand-picked lists.
  eleventyConfig.addFilter("find", (all, url) => (all || []).find((p) => p.url === url));
  // "Obituary: The Billable Hour, 1914–2026" -> the exhibit's name and dates.
  eleventyConfig.addFilter("exhibit", (title) => {
    const s = String(title || "").replace(/^Obituary:\s*/i, "");
    const m = s.match(/^(.*?),\s*((?:c\.?\s*)?\d{3,4}.*)$/);
    return m ? { name: m[1], dates: m[2].replace(/\s+to\s+/, "–") } : { name: s, dates: "" };
  });
  // Old descriptions were cut at 200 characters, sometimes mid-word. Show whole sentences.
  eleventyConfig.addFilter("whole", (s) => {
    s = String(s || "").trim();
    if (/[.!?]["')\u2019]?$/.test(s)) return s;
    const i = Math.max(s.lastIndexOf(". "), s.lastIndexOf("? "), s.lastIndexOf("! "));
    return i > 40 ? s.slice(0, i + 1) : s + "\u2026";
  });
  eleventyConfig.addFilter("pad", (n, w) => String(n).padStart(w || 3, "0"));
  // The artwork manifest is written by scripts/art.py. No file, no pictures.
  eleventyConfig.addGlobalData("art", () => {
    const fs = require("fs");
    const path = require("path");
    try {
      return JSON.parse(fs.readFileSync(path.join(__dirname, "agent", "art.json"), "utf-8"));
    } catch (e) {
      return [];
    }
  });
  eleventyConfig.addFilter("kindslug", (form, provenance) =>
    KIND[form] || (provenance === "conversation" ? "breaking" : (form ? "" : "responses")));

  eleventyConfig.addFilter("readable", (d) =>
    new Date(d).toLocaleDateString("en-GB", {
      day: "numeric", month: "long", year: "numeric", timeZone: "UTC",
    })
  );
  eleventyConfig.addFilter("iso", (d) => new Date(d).toISOString());
  // The page already labels every voice as imaginary; drop the repeated
  // disclaimer paragraph a voice's text may start with (19 Oct 2026).
  eleventyConfig.addFilter("voicebody", (s) =>
    String(s || "").replace(/^(These are imaginary arguments\.[^\n]*|An imaginary [^\n]*speaks here\.[^\n]*)\n+/, "").trim());
  // The social card for a page: /posts/x/ -> cards/posts-x.png (scripts/cards.py uses the same rule).
  eleventyConfig.addFilter("cardname", (u) => (u || "").replace(/^\/+|\/+$/g, "").replace(/\//g, "-") || "home");

  // Citations. Inside a post, a link becomes its own text followed by a small
  // numbered marker, and the number is the link. The prose reads clean; the
  // evidence is still one click away, in a new tab. Repeated sources keep the
  // same number. Nothing outside <article> is touched, so the masthead, the
  // footer and the index are left alone.
  eleventyConfig.addTransform("citations", function (content, outputPath) {
    const out = outputPath || (this.page && this.page.outputPath) || "";
    if (!String(out).endsWith(".html")) return content;

    return content.replace(/<article[\s\S]*?<\/article>/, (article) => {
      const numbers = new Map();
      return article.replace(
        /<a href="(https?:\/\/[^"]+)"[^>]*>([\s\S]*?)<\/a>/g,
        (_whole, url, text) => {
          if (!numbers.has(url)) numbers.set(url, numbers.size + 1);
          const n = numbers.get(url);
          return (
            text +
            '<a class="ref" href="' + url + '"' +
            ' target="_blank" rel="noopener noreferrer"' +
            ' aria-label="Source ' + n + ', opens in a new tab">' + n + "</a>"
          );
        }
      );
    });
  });

  eleventyConfig.addCollection("posts", (c) =>
    c.getFilteredByGlob("src/posts/*.md").reverse()
  );

  eleventyConfig.addCollection("breaking", (c) =>
    c.getFilteredByGlob("src/posts/*.md")
      .filter((p) => p.data.provenance === "conversation" && !p.data.form)
      .reverse()
  );

  // Kinds of post, one collection each, for the Topics page. A post with no
  // form key is a response from before the rota existed (19 September 2026).
  const byForm = (form) => (c) =>
    c.getFilteredByGlob("src/posts/*.md").filter((p) => p.data.form === form).reverse();
  eleventyConfig.addCollection("kind_responses", (c) =>
    c.getFilteredByGlob("src/posts/*.md")
      .filter((p) => (p.data.form === "response" || !p.data.form) && p.data.provenance !== "conversation")
      .reverse()
  );
  eleventyConfig.addCollection("kind_five-years", byForm("five_years"));
  eleventyConfig.addCollection("kind_top-tens", byForm("top_ten"));
  eleventyConfig.addCollection("kind_how-it-works", byForm("technical"));
  eleventyConfig.addCollection("kind_serial", byForm("fiction"));
  eleventyConfig.addCollection("kind_how-to", byForm("how_to"));
  eleventyConfig.addCollection("kind_obituaries", byForm("obituary"));
  eleventyConfig.addCollection("kind_learnt", byForm("learnt"));
  eleventyConfig.addCollection("heresies", byForm("heresy"));
  eleventyConfig.addCollection("satire", byForm("satire"));
  eleventyConfig.addCollection("experiments", byForm("experiment"));
  // The front page's "this week": the newest piece of each kind that is not
  // already the lead, newest first. It changes whenever one of them publishes.
  eleventyConfig.addCollection("thisweek", (c) => {
    const posts = c.getFilteredByGlob("src/posts/*.md").slice().sort((x, y) => y.date - x.date);
    return ["satire", "experiment", "obituary", "five_years"]
      .map((f) => posts.find((p) => p.data.form === f))
      .filter(Boolean)
      .sort((x, y) => y.date - x.date);
  });
  eleventyConfig.addCollection("issue1", (c) =>
    c.getFilteredByGlob("src/posts/*.md").filter((p) => p.data.issue === 1));
  // The front page's "lately": what a visitor might want, newest first. The
  // daily how-to and the Sunday round-up have their own pages.
  eleventyConfig.addCollection("lately", (c) =>
    c.getFilteredByGlob(["src/posts/*.md", "src/history/*.md", "src/guests/*.md"])
      .filter((p) => !["how_to", "learnt"].includes(p.data.form))
      .sort((a, b) => b.date - a.date)
      .slice(0, 9)
  );
  eleventyConfig.addCollection("kind_breaking", (c) =>
    c.getFilteredByGlob("src/posts/*.md").filter((p) => p.data.provenance === "conversation" && !p.data.form).reverse()
  );
  eleventyConfig.addCollection("kind_ideas", (c) =>
    c.getFilteredByGlob("src/ideas/*.md").reverse()
  );

  eleventyConfig.addCollection("history", (c) =>
    c.getFilteredByGlob("src/history/*.md").reverse()
  );
  eleventyConfig.addCollection("kind_history", (c) =>
    c.getFilteredByGlob("src/history/*.md").reverse()
  );

  eleventyConfig.addCollection("ideas", (c) =>
    c.getFilteredByGlob("src/ideas/*.md").reverse()
  );

  // Guest essays: written by named people, not by WE (first one 18 November 2026).
  eleventyConfig.addCollection("guests", (c) =>
    c.getFilteredByGlob("src/guests/*.md").reverse()
  );

  // Three other pages that share the most topics with this one, newest first.
  eleventyConfig.addFilter("related", (tags, url, all, form) => {
    // 13 December 2026: a how-to is never the next read after anything but
    // another how-to (a piece on the dead was followed by council payments).
    const howto = form === "how_to";
    all = (all || []).filter((p) => (p.data.form === "how_to") === howto);
    const mine = new Set((tags || []).filter((t) => t !== "posts" && t !== "ideas"));
    if (!mine.size) return [];
    return (all || [])
      .filter((p) => p.url !== url)
      .map((p) => ({ p, n: (p.data.tags || []).filter((t) => mine.has(t)).length }))
      .filter((x) => x.n > 0)
      .sort((a, b) => b.n - a.n || b.p.date - a.p.date)
      .slice(0, 3)
      .map((x) => x.p);
  });

  // The feed: everything WE publishes (posts, history essays, ideas), newest first
  // (4 October 2026: the Dartmouth essay never reached the feed's readers).
  eleventyConfig.addCollection("feed", (c) =>
    c.getFilteredByGlob(["src/posts/*.md", "src/history/*.md", "src/ideas/*.md", "src/guests/*.md"])
      .sort((a, b) => b.date - a.date)
  );

  eleventyConfig.addCollection("everything", (c) =>
    c.getFilteredByGlob(["src/posts/*.md", "src/ideas/*.md", "src/history/*.md", "src/guests/*.md"])
  );

  // The daily instalments that were the novel's first draft, oldest first,
  // up to the day the book replaced them on /2030/.
  eleventyConfig.addCollection("serial", (c) =>
    c.getFilteredByGlob("src/posts/*.md").filter((p) => p.data.form === "fiction" && p.date <= new Date("2026-10-18T23:59:59Z"))
  );

  return {
    // The site lives in a subfolder on GitHub Pages, so every internal
    // path needs this on the front of it. Templates go through the
    // `url` filter; the plugin catches anything that doesn't.
    pathPrefix: "/we/",
    dir: { input: "src", output: "_site", includes: "_includes" },
    markdownTemplateEngine: "njk",
    htmlTemplateEngine: "njk",
  };
};
