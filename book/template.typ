// размеры: грузинский текст и подписи — только через эти константы
#let GSZ = 11.5pt
#let BODY = 10pt    // русский основной текст
#let HINT = 9pt     // подсказки, задания
#let IPAZ = 7pt     // транскрипция под словом
#let TINY = 8pt   // ответы, источники
#let GINL = 10.5pt    // грузинское слово внутри русского текста
#let SCOL = 3.2cm   // единая колонка картинки в сценах
#let LINEGAP = 7pt  // между строками грузинского текста
#let GAP = 10pt      // стандартный вертикальный интервал
#let SECGAP = 14pt  // отступ после заголовка блока
#let NOTE = BODY   // абзацы справок
#let hint(b) = text(size: HINT, fill: luma(115), b)
#let tiny(b) = text(size: TINY, fill: luma(115), b)
#let ink = rgb("#2f4858")
#let rust = rgb("#b5623d")
#let grey = luma(115)
#let ipa-on = true  // транскрипция: одним флагом
#let book(body) = {
  set page(paper: "a5", margin: (x: 1.5cm, y: 1.4cm), footer: context if state("body-started", false).get() { align(center, text(size: TINY, fill: grey, counter(page).display())) })
  set text(font: "Arial Unicode MS", size: BODY, lang: "ru", fill: ink)
  set par(leading: 0.6em, spacing: 1em)
  show heading: none
  body
}
#let tsz = state("tsz", GSZ)
#let w(g, t, r) = box(inset: (right: 5pt, bottom: 6pt), stack(dir: ttb, spacing: 5pt, context text(size: tsz.get(), g), if ipa-on and t != "" { text(size: IPAZ, fill: grey, "[" + t + "]") }, if r != "" { text(size: TINY, fill: rgb("#7a5a3a"), style: "italic", r) }))
#let L(..p) = block(below: 2pt, p.pos().map(x => w(x.at(0), x.at(1), x.at(2, default: ""))).join())
#let chapter(n, ge, ru) = [#heading(level: 1)[#ru]] + block(below: 10pt, grid(columns: (auto, 1fr), column-gutter: 8pt, align: horizon, text(size: 26pt, fill: rust, n), [#text(size: 17pt, ge) \ #text(size: 9pt, fill: grey, ru)]))
#let sub(t) = block(above: 14pt, below: 6pt, sticky: true, text(size: HINT, fill: rust, tracking: 1.2pt, upper(t)))
#let sec(t) = [#metadata(t) <blk>] + block(above: 10pt, below: SECGAP, sticky: false, text(size: HINT, fill: rust, tracking: 1.2pt, upper(t)))
#let fig(p, wd: 100%) = image("figures/" + p + ".svg", width: wd)
#let scene(pic, wd, body) = block(breakable: false, below: GAP, grid(columns: (SCOL, 1fr), column-gutter: 12pt, align: horizon, align(center, fig(pic, wd: calc.min(wd, SCOL))), body))
#let scene2(a, b, wd, body) = block(breakable: false, below: GAP, stack(spacing: 6pt, grid(columns: (wd, wd), column-gutter: 8pt, fig(a, wd: wd), fig(b, wd: wd)), body))
#let card(ic, g, ru) = align(center, stack(spacing: 5pt, box(height: 1.7cm, align(bottom + center, image("figures/icon_" + ic + ".svg", height: 1.6cm))), text(size: GSZ, g), if ru != "" { text(size: TINY, fill: grey, ru) }))
#let note(body) = block(fill: luma(246), inset: 7pt, radius: 3pt, width: 100%, text(size: BODY, body))
#let g(s) = text(size: GINL, s)
#let tile(pic, wd, body) = block(breakable: false, stack(dir: ttb, spacing: 5pt, align(left, fig(pic, wd: wd)), [#tsz.update(GSZ) #body #tsz.update(GSZ)]))
#let tiles(..cells) = grid(columns: (1fr, 1fr), column-gutter: 2pt, row-gutter: 12pt, ..cells.pos())
// маленькая грамматическая сноска (как в LLPSI): строка с полоской слева
#let gn(body) = block(above: 2pt, below: 8pt, inset: (left: 7pt, y: 2pt), stroke: (left: 1.5pt + rust), text(size: HINT, fill: luma(80), body))
// блок «Полезно знать» (факты) — для заполнения свободных мест
#let info(body) = block(fill: rgb("#fffaf0"), stroke: (left: 2pt + rust), inset: 8pt, width: 100%, breakable: false, [#text(size: TINY, fill: rust, tracking: 1pt)[ПОЛЕЗНО ЗНАТЬ] \ #v(2pt) #text(size: BODY, body)])
// заполнитель: ставит самый большой из вариантов, который помещается на оставшуюся часть страницы
#let fill(..cands) = layout(size => {
  let r = none
  for c in cands.pos() {
    if r == none and measure(block(width: size.width, c)).height <= size.height - 6pt { r = c }
  }
  if r != none { block(width: 100%, r) }
})
// перенос страницы, только если страница уже заполнена больше чем на долю thr
#let cbreak(thr: 0.5) = context {
  let y = here().position().y
  if y > page.height * thr { pagebreak() }
}

// строка грузинского текста (без подстрочников)
#let Lp(s) = block(below: LINEGAP, text(size: GSZ, s))

// отладка: список блоков и страниц их начала (typst compile --input dbg=1)
#let dbg() = context if sys.inputs.at("dbg", default: none) != none {
  pagebreak()
  for e in query(<blk>) [#e.location().page(): #e.value \ ]
}
