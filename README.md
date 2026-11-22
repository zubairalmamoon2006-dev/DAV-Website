# DAV Team website

Static site, six pages: index (Home), about, projects, events, resources, team.

## View it
The kit's scripts are ES modules, so open it through a web server, not by double-clicking:

    cd site && python3 -m http.server 8000   # then open http://localhost:8000

Any static host works too (GitHub Pages, Netlify, the institute's web space).

## Edit it
All copy lives in build.py. Change it, then run `python3 build.py` to regenerate the .html files.
- Team photos: add square photos as img/team/<firstname>.jpg and swap the initials in `person()` for an <img>.
- Events: replace the two "empty" cards in the EVENTS block with real events.
- Phone numbers are left off on purpose (personal numbers).

Built with the Taste Skill (design-taste-frontend) kit in assets/; the network mesh is js/mesh.js.
