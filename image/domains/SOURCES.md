# Where the home's units in this composition come from

The household's image sits on top of the home and her personality (the maintainer, 2026-12-09, then Office Worker's): its composition includes the home's packages as they
are. A composition has no inheritance, and the plugin is installed alone, so they are kept here as copies, never
changed here; a difference is a re-sync. certify.sh checks nina-narratives' own against $NINA_NARRATIVES.

| Units | From | At |
|---|---|---|
| devices, timers, music, habits, temperament, escalate, routines, told, shared/again.llp, shared/offers.llp, taste_domain.llp, output_domain.llp, output_mood.llp | nina-narratives devices/ | 18e4d1c (the whole set, the final resync of 2026-12-16) |
| air, comfort, scenes (comfort's room words below its handles mark are the studio's) | nina-household-plugin domains/ (from nina-ha-plugin 493499b on) | 83d7458 (2026-12-19: boost starts a stopped unit first, 80aab8b; home_edge) |
| glow (her own since 2026-12-18: its host nina-live's, its light her map's) | nina-narratives devices/glow | a024a7b |
| agenda | nina-google-plugin domains/ | a0fd64c |
| iface/home.llp, iface/home.yaml, shared/home_world.llp, shared/live_map.llp, shared/home_map.llp | nina-household-plugin domains/ | b4d8da9 (home_world.llp: 83d7458, home_edge) |
| situations, commitments, attention, social, curiosity, self_model, persona, their *_domain.llp, interfaces/world/conversation.llp; capacity.llp's cognition types (tasks k1..k8) | nina-narratives workspaces/personality/domains (= nina-personality-plugin domains/) | 682751e (the user, 2026-12-19, "Unify them": her personality's cognition, not the office's Volume II; certify.sh checks them byte-equal) |
| ontology: **a link, never a copy** (the user, 2026-12-15) to nina-narratives' ontology/ beside this checkout; where nina-core runs, nina-live reads her own and checks this image's ontology units against hers | nina-narratives ontology/ | (linked) |

comfort/intent.yaml differs from nina-ha-plugin's below its `# --- handles` mark only: the studio's room words, from
world/office.map.json (nina-live catalog/world/gen_map.py's handles_block on that map).

The lights card and shared/scene_roles.llp are gone, as from the home (HOME-MODEL.md §10 step 7): her member devices
takes the devices by subject, and household_director routes ask_devices to it (scene_light_scope went: the exception
rides to the world).

shared/home_map.llp differs from the household's in one line: its members' type (`type domain`) also names the
personality's members (situations, commitments, attention, social, curiosity, self_model, persona).

No media member (the maintainer, 2026-12-10: the TV domain is gone from the home, a TV would be its own plugin; the
household's image drops it as the home did, the user 2026-12-12).
