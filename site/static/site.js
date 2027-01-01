(function () {
  function isPlainClick(e) {
    return e.button === 0 && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey;
  }

  function loadPlayer(player, start) {
    var id = player.getAttribute("data-yt");
    var src = "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0&modestbranding=1" + (start ? "&start=" + start : "");
    var frame = player.querySelector("iframe");
    if (!frame) {
      frame = document.createElement("iframe");
      frame.title = "YouTube video player";
      frame.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
      frame.allowFullscreen = true;
      frame.referrerPolicy = "strict-origin-when-cross-origin";
      player.innerHTML = "";
      player.appendChild(frame);
    }
    frame.src = src;
  }

  document.querySelectorAll(".player").forEach(function (player) {
    var poster = player.querySelector(".player-poster");
    if (!poster) return;
    poster.addEventListener("click", function (e) {
      if (!isPlainClick(e)) return;
      e.preventDefault();
      loadPlayer(player, 0);
    });
  });

  var mainPlayer = document.querySelector(".episode .player");
  if (mainPlayer) {
    document.querySelectorAll("[data-seek]").forEach(function (link) {
      link.addEventListener("click", function (e) {
        if (!isPlainClick(e)) return;
        e.preventDefault();
        loadPlayer(mainPlayer, parseInt(link.getAttribute("data-seek"), 10) || 0);
        var top = mainPlayer.getBoundingClientRect().top;
        if (top < 64 || top > window.innerHeight * 0.6) {
          window.scrollTo({ top: window.scrollY + top - 84, behavior: "smooth" });
        }
      });
    });
  }

  var filter = document.getElementById("episode-filter");
  var list = document.getElementById("episode-list");
  var empty = document.getElementById("filter-empty");
  if (filter && list) {
    var rows = Array.prototype.slice.call(list.querySelectorAll("[data-search]"));
    filter.addEventListener("input", function () {
      var terms = filter.value.toLowerCase().split(/\s+/).filter(Boolean);
      var shown = 0;
      rows.forEach(function (row) {
        var hay = row.getAttribute("data-search");
        var hit = terms.every(function (t) { return hay.indexOf(t) !== -1; });
        row.hidden = !hit;
        if (hit) shown++;
      });
      if (empty) empty.hidden = shown !== 0;
    });
  }
})();
