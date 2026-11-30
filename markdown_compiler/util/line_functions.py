'''
Each function takes a single line and transforms it in some way.

Four functions are stubs -- they return their input unchanged and must
be implemented.  Five are already implemented and must not be touched.
'''


def _pair(line, delim, open_tag, close_tag):
    '''
    Replace alternating pairs of delim with open_tag/close_tag.

    >>> _pair('a*b*c', '*', '<i>', '</i>')
    'a<i>b</i>c'
    >>> _pair('a*b', '*', '<i>', '</i>')
    'a*b'
    '''
    paired = 2 * (line.count(delim) // 2)
    out, i, seen = '', 0, 0
    while i < len(line):
        if line[i:i + len(delim)] == delim:
            seen += 1
            if seen <= paired:
                out += open_tag if seen % 2 == 1 else close_tag
            else:
                out += delim
            i += len(delim)
        else:
            out += line[i]
            i += 1
    return out


def compile_headers(line):
    '''
    Convert a markdown header line into an html header.

    >>> compile_headers('# This is the main header')
    '<h1> This is the main header</h1>'
    >>> compile_headers('## Second level')
    '<h2> Second level</h2>'
    >>> compile_headers('not a header')
    'not a header'
    '''
    level = 0
    while level < len(line) and line[level] == '#':
        level += 1
    if 1 <= level <= 6 and level < len(line) and line[level] == ' ':
        return f'<h{level}>' + line[level:] + f'</h{level}>'
    return line


def compile_italic_star(line):
    return _pair(line, '*', '<i>', '</i>')


def compile_italic_underscore(line):
    return _pair(line, '_', '<i>', '</i>')


def compile_strikethrough(line):
    return _pair(line, '~~', '<ins>', '</ins>')


def compile_bold_stars(line):
    return _pair(line, '**', '<b>', '</b>')


def compile_bold_underscore(line):
    return _pair(line, '__', '<b>', '</b>')


def compile_code_inline(line):
    out, inside, i = '', False, 0
    while i < len(line):
        if line[i:i + 3] == '```':
            out += '```'
            i += 3
            continue
        c = line[i]
        if c == '`':
            out += '</code>' if inside else '<code>'
            inside = not inside
        elif inside and c == '<':
            out += '&lt;'
        elif inside and c == '>':
            out += '&gt;'
        else:
            out += c
        i += 1
    return out


def compile_links(line):
    out = line
    while '[' in out and '](' in out:
        i = out.find('[')
        j = out.find('](', i)
        k = out.find(')', j)
        if j < 0 or k < 0:
            break
        out = out[:i] + f'<a href="{out[j+2:k]}">{out[i+1:j]}</a>' + out[k+1:]
    return out


def compile_images(line):
    '''
    Convert markdown images into html img tags.

    >>> compile_images('![Mike](https://x/y.png)')
    '<img src="https://x/y.png" alt="Mike" />'
    >>> compile_images('no image here')
    'no image here'
    '''
    out = line
    while '![' in out and '](' in out:
        i = out.find('![')
        j = out.find('](', i)
        k = out.find(')', j)
        if j < 0 or k < 0:
            break
        out = out[:i] + f'<img src="{out[j+2:k]}" alt="{out[i+2:j]}" />' + out[k+1:]
    return out
