// Fill the skills list from the skills repository's index, so a new skill shows up here
// without editing this page. If the index can't be loaded, the list in the HTML stays.
(function () {
  var list = document.getElementById("skills-list");
  if (!list || !window.fetch) return;
  var repo = "https://github.com/mrspacerobot/skills/tree/main/";
  fetch("https://raw.githubusercontent.com/mrspacerobot/skills/main/skills.json", { cache: "no-cache" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (data) {
      var skills = (data && data.skills) || [];
      if (!skills.length) return;
      var items = skills.map(function (s) {
        var li = document.createElement("li");
        var a = document.createElement("a");
        a.href = repo + s.path;
        a.textContent = s.name;
        var p = document.createElement("p");
        p.textContent = s.description;
        li.append(a, p);
        return li;
      });
      list.replaceChildren.apply(list, items);
    })
    .catch(function () {});
})();
