# Markdown to HTML compiler

![](https://github.com/thomasworth27/markdown-compiler-solutionish/actions/workflows/doctests.yml/badge.svg)&nbsp;
![](https://github.com/thomasworth27/markdown-compiler-solutionish/actions/workflows/flake8.yml/badge.svg)&nbsp;
![](https://github.com/thomasworth27/markdown-compiler-solutionish/actions/workflows/command_line.yml/badge.svg)&nbsp;

A simple project for converting markdown files to HTML.

Basic usage:
```
$ markdown-compiler example/README.md
```

<img src='examples/example.png' width=300px>

Fancy CSS formatting can be included with the flag `--add_css`:
```
$ markdown-compiler example/README.md --add_css
```

<img src='examples/example-css.png' width=300px>
