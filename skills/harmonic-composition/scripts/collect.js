// Evaluate in the rendered page (browser console or a browser tool) and save the result as JSON.
// Returns the measurements of the whole page that audit.py reads.
(() => {
  const frame = { width: document.documentElement.clientWidth, height: innerHeight };
  const box = (el) => el.getBoundingClientRect();
  const name = (el) => el.id ? `#${el.id}` : el.tagName.toLowerCase() + (el.classList[0] ? `.${el.classList[0]}` : '');
  const shown = [...document.querySelectorAll('body, body *')].filter((el) => {
    const { width, height } = box(el);
    return width > 0 && height > 0 && getComputedStyle(el).visibility !== 'hidden' && !el.closest('svg, canvas');
  });
  const gaps = [];
  const sizes = new Set();
  const cuts = [];
  const groups = [];
  const edges = [];
  const flows = (el) => shown.includes(el) && !/absolute|fixed/.test(getComputedStyle(el).position) && !/^inline(?!-)/.test(getComputedStyle(el).display);
  // A background, a border or a shadow already holds a group together, whatever the spacing.
  const boxed = (el) => {
    const style = getComputedStyle(el);
    return !/^(transparent|rgba\(0, 0, 0, 0\))$/.test(style.backgroundColor) || style.boxShadow !== 'none' || style.backgroundImage !== 'none'
      || ['Top', 'Right', 'Bottom', 'Left'].some((side) => parseFloat(style[`border${side}Width`]) > 0);
  };
  const stacked = (el) => {
    const parts = [...el.children].filter(flows);
    return parts.length > 1 && parts.slice(1).every((part, index) => box(part).top >= box(parts[index]).bottom - 1) ? parts : [];
  };
  for (const el of shown) {
    const parts = stacked(el);
    for (let index = 0; index < parts.length - 1; index += 1) {
      const [part, next] = [parts[index], parts[index + 1]];
      if (/^H[1-6]$/.test(next.tagName) && parts[index + 2] && !/^H[1-6]$/.test(part.tagName)) {
        groups.push({ kind: 'heading', outer: box(next).top - box(part).bottom, inner: box(parts[index + 2]).top - box(next).bottom, where: name(next) });
      }
      if (boxed(part) || boxed(next)) continue;
      const [above, below] = [stacked(part), stacked(next)];
      if (!above.length || !below.length) continue;
      const inside = [above, below].flatMap((list) => list.slice(1).map((child, at) => box(child).top - box(list[at]).bottom));
      groups.push({ kind: 'group', outer: box(below[0]).top - box(above.at(-1)).bottom, inner: Math.max(...inside), where: name(el) });
    }
    if ([...el.childNodes].some((node) => node.nodeType === 3 && node.data.trim()) && flows(el) && /^(start|left|-webkit-auto)$/.test(getComputedStyle(el).textAlign)) {
      edges.push(box(el).left + parseFloat(getComputedStyle(el).paddingLeft) + scrollX);
    }
  }
  for (const el of shown) {
    const style = getComputedStyle(el);
    for (const side of ['Top', 'Right', 'Bottom', 'Left']) gaps.push(parseFloat(style[`padding${side}`]));
    if ([...el.childNodes].some((node) => node.nodeType === 3 && node.data.trim())) sizes.add(parseFloat(style.fontSize));
    if (!/flex|grid/.test(style.display)) continue;
    gaps.push(parseFloat(style.rowGap), parseFloat(style.columnGap));

    // A cut is the middle of the gap between two large neighbours, as a share of their container.
    const outer = box(el);
    const left = outer.left + el.clientLeft + parseFloat(style.paddingLeft);
    const top = outer.top + el.clientTop + parseFloat(style.paddingTop);
    const width = el.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight);
    const height = el.clientHeight - parseFloat(style.paddingTop) - parseFloat(style.paddingBottom);
    const parts = [...el.children].filter((child) => shown.includes(child) && !/absolute|fixed/.test(getComputedStyle(child).position)).map(box);
    const next = (part, start, end) => parts.filter((other) => other[start] >= part[end] - 1).sort((a, b) => a[start] - b[start])[0];
    for (const part of parts) {
      const right = next(part, 'left', 'right');
      if (right && width > frame.width * 0.5 && height > frame.height * 0.2 && Math.min(part.width, right.width) > width * 0.15
        && Math.min(part.bottom, right.bottom) > Math.max(part.top, right.top)) {
        cuts.push({ axis: 'x', at: ((part.right + right.left) / 2 - left) / width, size: width, where: name(el) });
      }
      const below = next(part, 'top', 'bottom');
      if (below && height > frame.height * 0.6 && height < frame.height * 1.1 && Math.min(part.height, below.height) > height * 0.15
        && Math.min(part.right, below.right) > Math.max(part.left, below.left)) {
        cuts.push({ axis: 'y', at: ((part.bottom + below.top) / 2 - top) / height, size: height, where: name(el) });
      }
    }
  }
  const unique = [...new Map(cuts.map((cut) => [`${cut.axis}${cut.at.toFixed(3)}${cut.where}`, cut])).values()];
  return JSON.stringify({ frame, gaps: gaps.filter((gap) => gap > 0), sizes: [...sizes].sort((a, b) => a - b), cuts: unique, groups: groups.filter((group) => group.outer >= 0 && group.inner > 0), edges });
})();
