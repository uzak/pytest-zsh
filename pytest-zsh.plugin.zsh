# pytest test-name completion. Source after compinit.
_PYTEST_ZSH_DIR=${${(%):-%x}:A:h}

_pytest_zsh() {
  local -a tests
  tests=(${(f)"$(command python3 $_PYTEST_ZSH_DIR/autocomplete.py 2>/dev/null)"})
  compadd -a tests
}

compdef _pytest_zsh pytest py.test
