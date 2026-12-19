# nina-household-plugin: how Nina keeps a home

A skill plugin for [Nina](https://github.com/nina-ai-dev/nina-live). It carries no code and no process: only rules,
text and data. It binds her to no place and gives her no role: she is the same Nina with one more skill.

A home is its rooms and devices. The plugins that provide them find them: Home Assistant (`nina-ha-plugin`), or the
small device plugins (Tuya, Prana). This plugin is how she behaves with them, whichever plugin provides them.

- `domains/air`, `domains/comfort`, `domains/scenes`: her rules for a home's ventilation, a room's comfort and its
  scenes, as packages (their images in `domains/images.golden`), composed and certified in nina-narratives.
- `domains/iface/home.llp`, `domains/shared/`: the home's interface and map slots, which a provider's device
  packages plug into.
- `image/`: the image she runs when this plugin is installed (`plugin.yaml` `skill: composition:`): the home's
  members with her own and her personality's, shipped built and certified here (`image/README.md`).
- `day.yaml`, `initiative.yaml`, `moods.yaml`: the household's day, what she may bring up herself, and what a mood
  means for its devices.
- `charter/`, `principals.yaml` and the `binds:` block: read only by a nina-core from before `skill:`.

Nothing in her config chooses among installed plugins: of those that bring an image, the widest runs.

Design: nina-narratives `methodology/PREMISES-AND-ROLES.md`.
