# founder-workspace

Claude Code workspace with the [Founder skill pack](https://github.com/Jakeschincariol/founder-skill) (MIT) installed project-locally in `.claude/skills/`.

Any Claude Code session opened on this repo gets these commands:

`/founder-board` `/founder-competitors` `/founder-consumer` `/founder-pricing` `/founder-offer` `/founder-cfo` `/founder-marketing` `/founder-brand` `/founder-ops` `/founder-launch` `/founder-plan`

Run them in order; each writes its output to a `founder/` folder:

```
board -> competitors -> consumer -> pricing -> offer -> cfo -> marketing -> brand -> ops -> launch -> plan
```

The Python tools need Python 3.8+, nothing to pip install.
