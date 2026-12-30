# Sync Project

Sync Project, included in Research Core, helps resume an existing Git project on another machine
by checking its branch and declared Conda or renv environment.

Start in the intended checkout with its instructions, environment specifications, Git and the
relevant environment tools available. It checks local changes, updates from the intended upstream
branch and creates, updates or restores declared environments as needed. It stops for uncommitted
changes and asks how to combine changes when the local and remote histories have both advanced;
conflicts remain for review. It does not copy data stored outside Git, commit or push work, or
synchronize agent settings.

Try: "Sync this project on the cluster before I continue."
