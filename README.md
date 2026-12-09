# pytest-zsh

Fast zsh completion of pytest test ids (`file`, `file::Class`, `file::Class::test`),
without running pytest collection.

```
$ pytest tests/test_a.py::TestFoo::<TAB>
tests/test_a.py::TestFoo::test_one   tests/test_a.py::TestFoo::TestInner
```

## Install

Plain zsh: in `~/.zshrc`, **after** `compinit`:

```zsh
source ~/repos/pytest-zsh/pytest-zsh.plugin.zsh
```

oh-my-zsh:

```zsh
git clone <this repo> $ZSH_CUSTOM/plugins/pytest-zsh
plugins+=(pytest-zsh)
```

antidote / zinit / zplug: load the repo as a plugin (`pytest-zsh.plugin.zsh` is picked up automatically).

Requires `python3` on `PATH`. Hidden dirs, `node_modules` and virtualenvs are skipped.
